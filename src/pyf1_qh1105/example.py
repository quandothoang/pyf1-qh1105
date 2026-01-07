"""
F1 lap time parsing and statistics functions.

This module provides utility functions for working with Formula 1 
lap time data, including parsing lap time strings and calculating
basic statistics.
"""


def parse_lap_time(lap_time_str: str) -> float:
    """
    Parse a lap time string into total seconds.

    Lap times are typically formatted as "M:SS.mmm" where M is minutes,
    SS is seconds, and mmm is milliseconds.

    Parameters
    ----------
    lap_time_str : str
        Lap time in format "M:SS.mmm" (e.g., "1:32.456").

    Returns
    -------
    float
        Total time in seconds.

    Examples
    --------
    >>> parse_lap_time("1:32.456")
    92.456
    >>> parse_lap_time("1:20.000")
    80.0
    """
    parts = lap_time_str.split(":")
    if len(parts) == 2:
        minutes = int(parts[0])
        seconds = float(parts[1])
        return minutes * 60 + seconds
    else:
        return float(lap_time_str)


def format_lap_time(seconds: float) -> str:
    """
    Format seconds as a lap time string.

    Parameters
    ----------
    seconds : float
        Total time in seconds.

    Returns
    -------
    str
        Formatted lap time as "M:SS.mmm".

    Examples
    --------
    >>> format_lap_time(92.456)
    '1:32.456'
    >>> format_lap_time(80.0)
    '1:20.000'
    """
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    return f"{minutes}:{remaining_seconds:06.3f}"


def calculate_avg_lap(lap_times: list) -> float:
    """
    Calculate average lap time from a list of lap times in seconds.

    Parameters
    ----------
    lap_times : list
        List of lap times in seconds.

    Returns
    -------
    float
        Average lap time in seconds.

    Examples
    --------
    >>> calculate_avg_lap([92.0, 93.0, 94.0])
    93.0
    >>> calculate_avg_lap([])
    0.0
    """
    if not lap_times:
        return 0.0
    return sum(lap_times) / len(lap_times)


def find_fastest_lap(lap_times: list) -> tuple:
    """
    Find the fastest lap time and its lap number.

    Parameters
    ----------
    lap_times : list
        List of lap times in seconds.

    Returns
    -------
    tuple
        A tuple of (lap_number, fastest_time) where lap_number is 1-indexed.

    Examples
    --------
    >>> find_fastest_lap([92.456, 91.123, 93.876])
    (2, 91.123)
    >>> find_fastest_lap([])
    (0, 0.0)
    """
    if not lap_times:
        return (0, 0.0)
    fastest_time = min(lap_times)
    lap_number = lap_times.index(fastest_time) + 1
    return (lap_number, fastest_time)
