"""Unit & Validation tests for Manning, Darcy-Weisbach, Hazen-Williams, WSFU, Hunter, and Water Sizing."""

import math
import pytest
from app.core.exceptions import ValidationError
from app.engineering.hydraulics.open_channel import manning_depth_from_flow, manning_flow_from_depth
from app.engineering.hydraulics.pressure_loss import calculate_pressure_drop
from app.engineering.water_supply.water_sizing import size_water_pipe
from app.engineering.water_supply.wsfu_hunter import calculate_wsfu, hunter_wsfu_to_flow
from app.models.domain import FixtureItemInput


def test_manning_full_pipe_independent_hand_formula():
    """Verify Manning full-pipe flow against independent closed-form formula Q = (1/n)*(pi*D^2/4)*(D/4)^(2/3)*S^(1/2)."""
    D = 0.200  # m
    S = 0.01   # m/m
    n = 0.012
    expected_q_m3_s = (1.0 / n) * (math.pi * D**2 / 4.0) * ((D / 4.0) ** (2.0 / 3.0)) * (S ** 0.5)
    res = manning_flow_from_depth(D, D, S, n)
    assert pytest.approx(res.result, rel=1e-4) == expected_q_m3_s * 1000.0

    # Half-full pipe velocity equals full-pipe velocity in circular section
    res_half = manning_flow_from_depth(D, D / 2.0, S, n)
    assert pytest.approx(res_half.intermediate_calculation["velocity_m_s"], rel=1e-3) == res.intermediate_calculation["velocity_m_s"]

    # Inverse solver round-trip
    res_inv = manning_depth_from_flow(D, (expected_q_m3_s * 0.5), S, n)
    assert pytest.approx(res_inv.intermediate_calculation["filling_ratio_d_over_D"], rel=1e-2) == 0.5


def test_hazen_williams_independent_formula():
    D = 0.050  # m
    L = 100.0  # m
    Q = 0.002  # m3/s (2 L/s)
    C = 150.0
    expected_hf = 10.67 * L * (Q ** 1.852) / ((C ** 1.852) * (D ** 4.87))
    res = calculate_pressure_drop(Q, D, L, hazen_williams_c=C, method="Hazen-Williams")
    assert pytest.approx(res.intermediate_calculation["hf_hazen_williams_m"], rel=1e-4) == expected_hf


def test_wsfu_independent_cold_hot_total_and_hunter_bounds():
    items = [
        FixtureItemInput(
            fixture_code="LAVATORY", name_en="Lav", name_ar="مغسلة",
            quantity=10, dfu=1.0, wsfu_cold=0.5, wsfu_hot=0.5, wsfu_total=0.7
        )
    ]
    res = calculate_wsfu(items)
    assert res.intermediate_calculation["cold_wsfu"] == 5.0
    assert res.intermediate_calculation["hot_wsfu"] == 5.0
    assert res.intermediate_calculation["total_wsfu"] == 7.0  # != 5 + 5

    h_res = hunter_wsfu_to_flow(100.0, "flush_tank", continuous_demand_l_s=1.0)
    assert h_res.intermediate_calculation["intermittent_gpm"] == 57.4
    assert h_res.result > 3.6  # 57.4 GPM (~3.62 L/s) + 1.0 L/s

    with pytest.raises(ValidationError):
        hunter_wsfu_to_flow(5000.0, "flush_tank")  # Unapproved extrapolation forbidden


def test_water_pipe_sizing_uses_actual_id():
    sizes = [
        {"nominal_in": 0.75, "nominal_dn_mm": 25.0, "od_mm": 25.0, "wall_mm": 4.2, "id_mm": 16.6},
        {"nominal_in": 1.0, "nominal_dn_mm": 32.0, "od_mm": 32.0, "wall_mm": 5.4, "id_mm": 21.2},
        {"nominal_in": 1.25, "nominal_dn_mm": 40.0, "od_mm": 40.0, "wall_mm": 6.7, "id_mm": 26.6},
    ]
    res = size_water_pipe(flow_m3_s=0.0008, length_m=20.0, pipe_sizes=sizes, max_velocity_m_s=2.0)
    assert res.result == 26.6  # 21.2mm gives V=2.26 m/s > 2.0, so 26.6mm actual ID is selected
