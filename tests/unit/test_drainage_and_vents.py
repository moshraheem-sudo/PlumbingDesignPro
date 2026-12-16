"""Unit tests for drainage sizing, slope, vertical stacks, and vent design."""

import pytest
from app.core.exceptions import ValidationError
from app.database.seed import DRAINAGE_CAPACITY_SEED
from app.engineering.drainage.pipe_sizing import calculate_slope_and_inverts, size_drainage_pipe
from app.engineering.vents.vent_design import size_vent_and_check_trap_arm
from app.models.domain import ComplianceStatus, VerificationStatus
from app.units.registry import SlopeUnit


def _caps():
    return [
        {
            "pipe_category": r[0],
            "nominal_in": r[1],
            "slope_in_per_ft": r[2],
            "max_dfu": r[3],
            "max_dfu_per_interval": r[4],
        }
        for r in DRAINAGE_CAPACITY_SEED
    ]


def test_drainage_branch_vs_building_drain():
    caps = _caps()
    # 30 DFU: Horizontal branch requires 4 in (3 in max is 20), Building drain at 1/4 in/ft fits in 3 in (max 42)
    res_branch = size_drainage_pipe(30.0, "Horizontal Fixture Branch", 0.25, caps)
    res_main = size_drainage_pipe(30.0, "Building Drain", 0.25, caps)
    assert res_branch.result == 4.0
    assert res_main.result == 3.0


def test_downstream_diameter_reduction_prohibited():
    caps = _caps()
    res = size_drainage_pipe(
        total_dfu=15.0,
        pipe_type="Building Drain",
        slope_in_per_ft=0.25,
        capacities=caps,
        selected_diameter_in=3.0,
        upstream_diameter_in=4.0,
        verification_status=VerificationStatus.VERIFIED_OFFICIAL,
    )
    assert res.compliance_status == ComplianceStatus.FAIL
    assert any("smaller than upstream" in w for w in res.warnings)


def test_slope_and_invert_negative_rejected():
    res = calculate_slope_and_inverts(20.0, 10.0, 2.0, SlopeUnit.PERCENT, nominal_diameter_in=4.0)
    assert pytest.approx(res.result, rel=1e-4) == 9.6
    with pytest.raises(ValidationError):
        calculate_slope_and_inverts(20.0, 10.0, -1.0, SlopeUnit.PERCENT)


def test_vent_and_trap_arm():
    vent_caps = [{"drain_size_in": 3.0, "dfu": 42.0, "vent_size_in": 1.5, "max_developed_length_ft": 30.0}]
    trap_lims = [{"trap_size_in": 2.0, "slope_in_per_ft": 0.25, "max_distance_ft": 8.0}]
    res = size_vent_and_check_trap_arm(
        vent_type="Individual Vent",
        drain_size_in=3.0,
        connected_dfu=24.0,
        developed_length_ft=20.0,
        trap_size_in=2.0,
        trap_arm_length_ft=10.0,  # exceeds 8 ft
        trap_arm_slope_in_ft=0.25,
        vent_capacities=vent_caps,
        trap_arm_limits=trap_lims,
        verification_status=VerificationStatus.VERIFIED_OFFICIAL,
    )
    assert res.result == 1.5
    assert res.compliance_status == ComplianceStatus.FAIL
