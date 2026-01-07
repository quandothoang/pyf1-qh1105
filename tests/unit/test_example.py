"""Tests for example module."""

from pyf1_qh1105.example import (
    parse_lap_time,
    format_lap_time,
    calculate_avg_lap,
    find_fastest_lap
)


def test_parse_lap_time():
    """Test parsing lap time string to seconds."""
    assert parse_lap_time("1:32.456") == 92.456
    assert parse_lap_time("1:20.000") == 80.0
    assert parse_lap_time("0:59.999") == 59.999


def test_format_lap_time():
    """Test formatting seconds to lap time string."""
    assert format_lap_time(92.456) == "1:32.456"
    assert format_lap_time(80.0) == "1:20.000"


def test_calculate_avg_lap():
    """Test average lap time calculation."""
    lap_times = [92.0, 93.0, 94.0]
    assert calculate_avg_lap(lap_times) == 93.0
    assert calculate_avg_lap([]) == 0.0


def test_find_fastest_lap():
    """Test finding fastest lap."""
    lap_times = [92.456, 91.123, 93.876]
    lap_num, fastest = find_fastest_lap(lap_times)
    assert lap_num == 2
    assert fastest == 91.123
    assert find_fastest_lap([]) == (0, 0.0)
