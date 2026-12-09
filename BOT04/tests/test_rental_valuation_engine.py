from datetime import date

from rental_valuation_engine import estimate_rent


def target():
    return {"property_type": "Departamento", "commune": "Ñuñoa", "area_m2": 50,
            "building_id": "B-1", "bedrooms": 2, "bathrooms": 1}


def comps():
    return [
        {"property_type": "Departamento", "commune": "Ñuñoa", "area_m2": 50,
         "monthly_rent_clp": 500000, "evidence_type": "active_listing",
         "observed_at": "2026-12-01", "distance_m": 100, "building_id": "B-1",
         "url": "https://example.com/1"},
        {"property_type": "Departamento", "commune": "Ñuñoa", "area_m2": 48,
         "monthly_rent_clp": 480000, "evidence_type": "active_listing",
         "observed_at": "2026-12-02", "distance_m": 200, "building_id": "B-1",
         "url": "https://example.com/2"},
        {"property_type": "Departamento", "commune": "Ñuñoa", "area_m2": 52,
         "monthly_rent_clp": 520000, "evidence_type": "active_listing",
         "observed_at": "2026-12-03", "distance_m": 300, "building_id": "B-1",
         "url": "https://example.com/3"},
    ]


def test_uses_same_building_when_sample_is_sufficient():
    result = estimate_rent(target(), comps(), today=date(2026, 12, 9))
    assert result.status == "ok"
    assert result.spatial_tier == "Mismo edificio/condominio"
    assert result.comparable_count == 3
    assert result.active_listing_count == 3
    assert result.verified_lease_count == 0
    assert result.confidence == "Baja"


def test_rejects_old_or_wrong_type_comparables():
    rows = comps()
    rows.append({**comps()[0], "observed_at": "2025-01-01", "url": "https://example.com/old"})
    rows.append({**comps()[0], "property_type": "Casa", "url": "https://example.com/house"})
    result = estimate_rent(target(), rows, today=date(2026, 12, 9))
    assert result.comparable_count == 3
    assert result.contextual_count == 2


def test_insufficient_sample_is_not_invented():
    result = estimate_rent(target(), comps()[:1], today=date(2026, 12, 9))
    assert result.status == "ok"
    assert result.comparable_count == 1
    assert result.confidence == "Baja"
    assert result.rent_monthly_clp is not None


def test_no_valid_comparables_returns_insufficient():
    result = estimate_rent(target(), [], today=date(2026, 12, 9))
    assert result.status == "insufficient_data"
    assert result.rent_monthly_clp is None
