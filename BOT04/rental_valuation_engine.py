"""BOT04 rental valuation engine. Published asking rents are not signed leases."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import date, datetime, timezone
from math import exp, isfinite
from statistics import median
from typing import Any, Iterable

from rental_evidence_classifier import classify_rental_evidence


@dataclass
class RentalValuation:
    status: str
    rent_monthly_clp: float | None
    low_monthly_clp: float | None
    high_monthly_clp: float | None
    rent_clp_m2_month: float | None
    confidence: str
    comparable_count: int
    verified_lease_count: int
    active_listing_count: int
    contextual_count: int
    spatial_tier: str
    method: str
    warnings: list[str]
    used_comparables: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _norm(value: Any) -> str:
    return str(value or "").strip().casefold()


def _parse_date(value: Any) -> date | None:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    try:
        return date.fromisoformat(str(value)[:10])
    except (TypeError, ValueError):
        return None


def _weighted_quantile(values: list[float], weights: list[float], q: float) -> float:
    pairs = sorted(zip(values, weights), key=lambda item: item[0])
    total = sum(w for _, w in pairs)
    if not pairs or total <= 0:
        raise ValueError("No hay pesos positivos para calcular el cuantil.")
    threshold, cumulative = q * total, 0.0
    for value, weight in pairs:
        cumulative += weight
        if cumulative >= threshold:
            return value
    return pairs[-1][0]


def _weight(target: dict[str, Any], comp: dict[str, Any], today: date) -> float:
    # Attribute differences influence similarity only; they never create monetary adjustments.
    distance = comp.get("distance_m")
    spatial = exp(-float(distance) / 700) if distance not in (None, "") else 0.55
    target_area, comp_area = float(target["area_m2"]), float(comp["area_m2"])
    size = min(target_area, comp_area) / max(target_area, comp_area)
    observed = _parse_date(comp.get("observed_at") or comp.get("published_at"))
    age_days = max(0, (today - observed).days) if observed else 365
    recency = exp(-age_days / 120)
    evidence = _norm(comp.get("evidence_type"))
    evidence_factor = 1.0 if evidence == "verified_lease" else 0.75
    similarity = 1.0
    for field in ("bedrooms", "bathrooms", "parking", "furnished"):
        a, b = target.get(field), comp.get(field)
        if a is not None and b is not None and _norm(a) != _norm(b):
            similarity *= 0.90
    return max(0.001, spatial * (size ** 1.5) * recency * evidence_factor * similarity)


def estimate_rent(
    target: dict[str, Any],
    comparables: Iterable[dict[str, Any]],
    *,
    today: date | None = None,
    max_age_days: int = 180,
    min_sample: int = 3,
) -> RentalValuation:
    """Estimate monthly rent using validated asking rents/leases and progressive spatial tiers.

    Required target keys: property_type, commune, area_m2.
    Required comparable keys: property_type, commune, area_m2, monthly_rent_clp,
    evidence_type, observed_at. Optional: building_id, distance_m, attributes, url.
    """
    for key in ("property_type", "commune", "area_m2"):
        if key not in target or target[key] in (None, ""):
            raise ValueError(f"Falta antecedente del inmueble: {key}")
    area = float(target["area_m2"])
    if not isfinite(area) or area <= 0:
        raise ValueError("La superficie útil/arrendable debe ser mayor que cero.")
    today = today or datetime.now(timezone.utc).date()
    warnings: list[str] = []
    valid: list[dict[str, Any]] = []
    contextual = 0
    for raw in comparables:
        c = dict(raw)
        observed = _parse_date(c.get("observed_at") or c.get("published_at"))
        try:
            rent, comp_area = float(c.get("monthly_rent_clp")), float(c.get("area_m2"))
        except (TypeError, ValueError):
            contextual += 1
            continue
        if not observed or (today - observed).days > max_age_days or rent <= 0 or comp_area <= 0:
            contextual += 1
            continue
        if _norm(c.get("property_type")) != _norm(target["property_type"]):
            contextual += 1
            continue
        if _norm(c.get("commune")) != _norm(target["commune"]):
            contextual += 1
            continue
        if c.get("currency", "CLP") != "CLP" or c.get("period", "monthly") != "monthly":
            contextual += 1
            continue
        evidence_class = classify_rental_evidence(c.get("evidence_type"))
        if evidence_class not in {"verified_lease", "active_listing"}:
            contextual += 1
            continue
        c["observed_date"] = observed.isoformat()
        c["rent_clp_m2_month"] = rent / comp_area
        c["evidence_type"] = evidence_class
        valid.append(c)

    if not valid:
        return RentalValuation("insufficient_data", None, None, None, None, "Insuficiente",
                               0, 0, 0, contextual, "Ninguno", "Sin comparables válidos",
                               ["No hay avisos o contratos compatibles, vigentes y normalizados."], [])

    # Prefer same building, then grow radius progressively. Keep a traceable tier label.
    building_id = target.get("building_id")
    tiers: list[tuple[str, list[dict[str, Any]]]] = []
    if building_id:
        same = [c for c in valid if c.get("building_id") and c["building_id"] == building_id]
        if same:
            tiers.append(("Mismo edificio/condominio", same))
    for radius in (500, 1000, 2000):
        within = [c for c in valid if c.get("distance_m") not in (None, "") and float(c["distance_m"]) <= radius]
        tiers.append((f"Radio ≤ {radius} m", within))
    tiers.append(("Misma comuna (contextual)", valid))

    chosen_tier, chosen = tiers[-1]
    for label, rows in tiers:
        if len(rows) >= min_sample:
            chosen_tier, chosen = label, rows
            break
    if len(chosen) < min_sample:
        warnings.append(f"Muestra reducida: {len(chosen)} comparable(s); estimación de baja confianza.")
    if chosen_tier == "Misma comuna (contextual)":
        warnings.append("Se amplió a la comuna; las referencias pueden no representar el mismo microsector.")
    if not any(c["evidence_type"] == "verified_lease" for c in chosen):
        warnings.append("La muestra contiene solo precios solicitados; no representa cánones de contratos cerrados.")

    # De-duplicate by stable listing/property ID, falling back to canonical URL.
    dedup: dict[str, dict[str, Any]] = {}
    for c in chosen:
        key = str(c.get("property_id") or c.get("listing_id") or c.get("url") or
                  f'{c.get("address","")}|{c["area_m2"]}|{c["monthly_rent_clp"]}')
        old = dedup.get(key)
        if old is None or c["observed_date"] > old["observed_date"]:
            dedup[key] = c
    chosen = list(dedup.values())
    weights = [_weight(target, c, today) for c in chosen]
    values = [float(c["rent_clp_m2_month"]) for c in chosen]
    unit = _weighted_quantile(values, weights, .5)
    low_unit = _weighted_quantile(values, weights, .25)
    high_unit = _weighted_quantile(values, weights, .75)
    central, low, high = unit * area, low_unit * area, high_unit * area
    lease_count = sum(c["evidence_type"] == "verified_lease" for c in chosen)
    listing_count = sum(c["evidence_type"] == "active_listing" for c in chosen)
    spread = (high - low) / central if central else 1
    confidence = "Alta" if len(chosen) >= 8 and lease_count >= 4 and spread <= .25 else (
        "Media" if len(chosen) >= 5 and spread <= .40 else "Baja")
    if not any(c.get("url") for c in chosen):
        warnings.append("No hay URL de origen en uno o más comparables; verificar trazabilidad antes de entregar.")
    used = []
    for c, weight in zip(chosen, weights):
        row = dict(c)
        row["weight"] = round(weight, 5)
        used.append(row)
    method = "Mediana ponderada de renta mensual por m²; pondera proximidad, tamaño, recencia y evidencia."
    return RentalValuation("ok", round(central), round(low), round(high), round(unit, 2),
                           confidence, len(chosen), lease_count, listing_count, contextual,
                           chosen_tier, method, warnings, used)
