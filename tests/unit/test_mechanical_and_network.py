"""Unit tests for pumps, tanks, DHW, stormwater, interceptors, and NetworkX graph."""

import pytest
from app.core.exceptions import NetworkTopologyError
from app.engineering.hot_water.dhw_design import calculate_dhw_from_wsfu, calculate_dhw_system
from app.engineering.interceptors.interceptor_design import size_interceptor
from app.engineering.pumps.pump_design import (
    calculate_booster_pump,
    calculate_pump_from_flow_tdh,
    calculate_sewage_lift_station,
)
from app.engineering.stormwater.storm_design import calculate_stormwater_runoff
from app.engineering.tanks.tank_design import calculate_water_tank
from app.models.domain import ComplianceStatus
from app.network.graph_model import SanitaryNetworkGraph, WaterNetworkGraph


def test_booster_and_lift_station():
    b = calculate_booster_pump(0.004, 24.0, 6.0, 15.0, pump_efficiency=0.70)
    assert b.result == 44.0  # 24 + 6 + 15 - 1.0 suction
    assert b.compliance_status == ComplianceStatus.PASS

    s = calculate_sewage_lift_station(0.003, 0.008, 8.0, 2.0, 0.100)
    assert s.result > 0
    assert s.intermediate_calculation["starts_per_hour"] <= 6.1

    p_direct = calculate_pump_from_flow_tdh(0.004, 45.0, pump_efficiency=0.70)
    assert pytest.approx(p_direct.intermediate_calculation["pressure_bar"], rel=1e-2) == 4.405
    assert p_direct.intermediate_calculation["selected_standard_motor_kw"] >= 2.2


def test_tank_dhw_storm_interceptor():
    t = calculate_water_tank(100, 200.0, 2.0, operational_reserve_fraction=0.10)
    assert pytest.approx(t.result, rel=1e-4) == 44.0  # 100*200*2/1000 * 1.1

    d = calculate_dhw_system(1000.0)
    assert d.result > 0
    assert d.intermediate_calculation["selected_commercial_tank_L"] == 800
    assert d.intermediate_calculation["thermal_expansion_tank_L"] > 0

    d_wsfu = calculate_dhw_from_wsfu(hot_wsfu=25.0, system_type="flush_tank", peak_hour_diversity_factor=0.45)
    assert d_wsfu.intermediate_calculation["selected_commercial_tank_L"] >= 500
    assert d_wsfu.intermediate_calculation["hunter_instantaneous_gpm"] > 20.0

    st = calculate_stormwater_runoff(catchment_area_m2=1000.0, rainfall_intensity_mm_h=72.0, runoff_coefficient=0.9)
    assert pytest.approx(st.result, rel=1e-4) == 18.0  # 0.9 * 72 * 1000 / 3600

    ic = size_interceptor("Grease Interceptor", 1.0, retention_time_min=30.0)
    assert ic.result == 1800.0


def test_networkx_sanitary_accumulation_and_cycle_detection():
    g = SanitaryNetworkGraph()
    g.add_node("A", dfu=3.0)
    g.add_node("B", dfu=1.0)
    g.add_node("OUT", node_type="outfall", dfu=0.0)
    g.add_pipe("P1", "A", "OUT")
    g.add_pipe("P2", "B", "OUT")
    res = g.validate_and_accumulate_dfu()
    assert res["node_cumulative_dfu"]["OUT"] == 4.0

    # Cycle detection
    g.add_pipe("BAD", "OUT", "A")
    with pytest.raises(NetworkTopologyError):
        g.validate_and_accumulate_dfu()


def test_water_looped_network():
    w = WaterNetworkGraph()
    for n in ["S", "A", "B", "C"]:
        w.add_node(n)
    w.add_pipe("1", "S", "A")
    w.add_pipe("2", "A", "B")
    w.add_pipe("3", "B", "C")
    w.add_pipe("4", "C", "S")
    topo = w.analyze_topology()
    assert topo["is_connected"] is True
    assert topo["is_looped"] is True
    assert topo["num_loops"] == 1
