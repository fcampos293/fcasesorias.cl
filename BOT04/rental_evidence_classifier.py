"""Classify rental observations without conflating asking prices and signed leases."""

ALIASES = {
    "verified_lease": {"lease_verified", "contrato_verificado", "arriendo_cerrado",
                       "contrato_cerrado", "renta_efectiva"},
    "active_listing": {"active_listing", "aviso_activo", "oferta_publicada",
                       "listing_current", "arriendo publicado"},
    "historical_listing": {"historical_listing", "aviso_historico", "oferta_historica",
                           "publicacion_retirada"},
    "aggregate": {"aggregate", "dato_agregado", "estadistica_proveedor", "market_report"},
}


def classify_rental_evidence(value: object) -> str:
    key = str(value or "").strip().casefold()
    for category, aliases in ALIASES.items():
        if key in aliases:
            return category
    return "unknown"


def is_eligible_rental_evidence(value: object) -> bool:
    return classify_rental_evidence(value) in {"verified_lease", "active_listing"}
