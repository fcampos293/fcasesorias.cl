"""Financial calculations for BOT04; assumptions must be supplied explicitly."""
from __future__ import annotations


def gross_rental_yield(monthly_rent_clp: float, property_value_clp: float) -> float:
    if monthly_rent_clp < 0 or property_value_clp <= 0:
        raise ValueError("La renta no puede ser negativa y el valor debe ser positivo.")
    return round(monthly_rent_clp * 12 / property_value_clp * 100, 2)


def net_rental_yield(
    monthly_rent_clp: float,
    property_value_clp: float,
    *,
    annual_owner_costs_clp: float = 0,
    vacancy_months_per_year: float = 0,
    one_time_costs_clp: float = 0,
) -> float:
    if monthly_rent_clp < 0 or property_value_clp <= 0:
        raise ValueError("La renta no puede ser negativa y el valor debe ser positivo.")
    if annual_owner_costs_clp < 0 or one_time_costs_clp < 0:
        raise ValueError("Los costos no pueden ser negativos.")
    if not 0 <= vacancy_months_per_year <= 12:
        raise ValueError("La vacancia hipotética debe estar entre 0 y 12 meses.")
    annual_income = monthly_rent_clp * (12 - vacancy_months_per_year)
    net_income = annual_income - annual_owner_costs_clp - one_time_costs_clp
    return round(net_income / property_value_clp * 100, 2)


def rental_scenarios(
    base_monthly_rent_clp: float,
    *,
    conservative_factor: float = 0.95,
    optimistic_factor: float = 1.05,
    vacancy_months: tuple[float, float, float] = (2.0, 1.0, 0.5),
) -> dict[str, dict[str, float]]:
    if base_monthly_rent_clp < 0:
        raise ValueError("La renta base no puede ser negativa.")
    factors = {"conservador": conservative_factor, "central": 1.0, "optimista": optimistic_factor}
    result = {}
    for (name, factor), months in zip(factors.items(), vacancy_months):
        if factor <= 0 or not 0 <= months <= 12:
            raise ValueError("Supuestos de escenario fuera de rango.")
        rent = base_monthly_rent_clp * factor
        result[name] = {
            "renta_mensual_clp": round(rent),
            "ingreso_anual_bruto_ajustado_vacancia_clp": round(rent * (12 - months)),
            "vacancia_hipotetica_meses": months,
        }
    return result
