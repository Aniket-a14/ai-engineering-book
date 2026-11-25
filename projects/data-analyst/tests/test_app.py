import csv
import pytest
from app import analyse, validate_plan


def test_known_means_and_chart():
    result = analyse()
    assert result["means"] == {"North": 22.0, "South": 20.0}
    assert result["highest"] == "North"
    assert "North:" in result["chart"]


def test_bad_plan_is_rejected():
    with pytest.raises(ValueError, match="unsupported"):
        validate_plan({"operation": "python", "code": "print(1)"}, ["region", "minutes"])


def test_bad_numeric_value_is_rejected(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("region,minutes,date\nNorth,nope,2026-01-01\n")
    with pytest.raises(ValueError, match="numeric"):
        analyse(path)


def test_bad_date_is_rejected(tmp_path):
    path = tmp_path / "bad-date.csv"
    path.write_text("region,minutes,date\nNorth,20,not-a-date\n")
    with pytest.raises(ValueError, match="date"):
        analyse(path)
