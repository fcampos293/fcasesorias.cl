import pytest

from rental_financials import gross_rental_yield, net_rental_yield, rental_scenarios


def test_gross_yield():
    assert gross_rental_yield(500_000, 100_000_000) == 6.0


def test_net_yield_includes_costs_and_vacancy():
    result = net_rental_yield(500_000, 100_000_000, annual_owner_costs_clp=600_000,
                              vacancy_months_per_year=1)
    assert result == 4.9


def test_invalid_value_rejected():
    with pytest.raises(ValueError):
        gross_rental_yield(500_000, 0)


def test_scenarios_are_explicit():
    result = rental_scenarios(500_000)
    assert result["conservador"]["vacancia_hipotetica_meses"] == 2
    assert result["central"]["renta_mensual_clp"] == 500_000
