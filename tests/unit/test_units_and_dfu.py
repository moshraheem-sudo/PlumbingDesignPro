"""Unit tests for unit conversions, slope conversions, and DFU calculator."""

import pytest
from app.core.exceptions import UnitConversionError, ValidationError
from app.engineering.drainage.dfu_calculator import calculate_dfu
from app.models.domain import ComplianceStatus, FixtureItemInput, VerificationStatus
from app.units.registry import SlopeUnit, convert_value, decimal_to_slope, slope_to_decimal, to_si


def test_si_and_flow_conversions():
    assert pytest.approx(to_si(100.0, "mm"), rel=1e-6) == 0.1
    assert pytest.approx(convert_value(1.0, "L/s", "gallon/minute"), rel=1e-3) == 15.8503


def test_slope_conversions():
    dec = slope_to_decimal(2.0, SlopeUnit.PERCENT)
    assert pytest.approx(dec, rel=1e-6) == 0.02
    assert pytest.approx(decimal_to_slope(dec, SlopeUnit.MM_PER_M), rel=1e-6) == 20.0
    assert pytest.approx(decimal_to_slope(dec, SlopeUnit.RATIO_1_N), rel=1e-6) == 50.0
    assert pytest.approx(slope_to_decimal(0.25, SlopeUnit.IN_PER_FT), rel=1e-6) == 0.25 / 12.0

    with pytest.raises(UnitConversionError):
        slope_to_decimal(-1.0, SlopeUnit.PERCENT)


def test_dfu_zero_and_accumulation():
    res_zero = calculate_dfu([])
    assert res_zero.result == 0.0
    assert res_zero.compliance_status == ComplianceStatus.NOT_VERIFIED

    items = [
        FixtureItemInput(fixture_code="WC_PRIV_TANK", name_en="WC", name_ar="مرحاض", quantity=2, dfu=3.0, room_name="Bath 1", floor_name="F1"),
        FixtureItemInput(fixture_code="LAVATORY", name_en="Lav", name_ar="مغسلة", quantity=2, dfu=1.0, room_name="Bath 1", floor_name="F1"),
    ]
    res = calculate_dfu(items, verification_status=VerificationStatus.VERIFIED_OFFICIAL)
    assert res.result == 8.0
    assert res.compliance_status == ComplianceStatus.PASS


def test_dfu_bathroom_group_double_counting_warning():
    items = [
        FixtureItemInput(fixture_code="BG_1_6_TANK", name_en="BG", name_ar="مجموعة", quantity=1, dfu=5.0, is_bathroom_group=True, room_name="Bath 1", floor_name="F1"),
        FixtureItemInput(fixture_code="WC_PRIV_TANK", name_en="WC", name_ar="مرحاض", quantity=1, dfu=3.0, is_bathroom_group=False, room_name="Bath 1", floor_name="F1"),
    ]
    res = calculate_dfu(items, verification_status=VerificationStatus.VERIFIED_OFFICIAL)
    assert res.compliance_status == ComplianceStatus.WARNING
    assert len(res.warnings) == 1
