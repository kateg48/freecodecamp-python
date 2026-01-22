"""
Module for time calculation and formatting.

This module provides functionality for adding time durations to a start time,
handling 12-hour format (AM/PM), day of week calculations, and displaying
the number of days elapsed.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Final


class DayOfWeek(str, Enum):
    """Days of the week enumeration."""
    MONDAY = 'Monday'
    TUESDAY = 'Tuesday'
    WEDNESDAY = 'Wednesday'
    THURSDAY = 'Thursday'
    FRIDAY = 'Friday'
    SATURDAY = 'Saturday'
    SUNDAY = 'Sunday'
    
    @classmethod
    def from_string(cls, day_str: str) -> DayOfWeek | None:
        """
        Create DayOfWeek from string (case-insensitive).
        
        Args:
            day_str: String representation of day
            
        Returns:
            DayOfWeek instance or None if not found
        """
        day_normalized = day_str.strip().capitalize()
        try:
            return cls(day_normalized)
        except ValueError:
            return None
    
    @classmethod
    def get_all_days(cls) -> list[DayOfWeek]:
        """Get all days of the week in order."""
        return list(cls)


class TimePeriod(str, Enum):
    """AM/PM time period enumeration."""
    AM = 'AM'
    PM = 'PM'
    
    def to_24_hour_offset(self) -> int:
        """
        Get the offset to add to 12-hour format to convert to 24-hour.
        
        Returns:
            0 for AM, 12 for PM
        """
        return 12 if self == TimePeriod.PM else 0


# Constants
HOURS_PER_DAY: Final[int] = 24
MINUTES_PER_HOUR: Final[int] = 60
HOURS_FOR_PM: Final[int] = 12
MIDNIGHT_HOUR: Final[int] = 12


@dataclass(frozen=True, slots=True)
class Time:
    """
    Represents a time in 24-hour format.
    
    Attributes:
        hours: Hours (0-23)
        minutes: Minutes (0-59)
    """
    hours: int
    minutes: int
    
    def __post_init__(self) -> None:
        """Validate time values after initialization."""
        if not (0 <= self.hours < HOURS_PER_DAY):
            raise ValueError(f"Hours must be between 0 and {HOURS_PER_DAY - 1}")
        if not (0 <= self.minutes < MINUTES_PER_HOUR):
            raise ValueError(f"Minutes must be between 0 and {MINUTES_PER_HOUR - 1}")
    
    def to_12_hour_format(self) -> tuple[int, TimePeriod]:
        """
        Convert 24-hour format to 12-hour format.
        
        Returns:
            Tuple of (hours in 12-hour format, AM/PM period)
        """
        if self.hours == 0:
            return (MIDNIGHT_HOUR, TimePeriod.AM)
        elif self.hours < HOURS_FOR_PM:
            return (self.hours, TimePeriod.AM)
        elif self.hours == HOURS_FOR_PM:
            return (MIDNIGHT_HOUR, TimePeriod.PM)
        else:
            return (self.hours - HOURS_FOR_PM, TimePeriod.PM)
    
    def add_minutes(self, minutes_to_add: int) -> Time:
        """
        Add minutes to this time.
        
        Args:
            minutes_to_add: Number of minutes to add (can be negative)
            
        Returns:
            New Time object with added minutes
        """
        total_minutes = self.hours * MINUTES_PER_HOUR + self.minutes + minutes_to_add
        new_hours = (total_minutes // MINUTES_PER_HOUR) % HOURS_PER_DAY
        new_minutes = total_minutes % MINUTES_PER_HOUR
        days_passed = total_minutes // (HOURS_PER_DAY * MINUTES_PER_HOUR)
        
        # Handle negative minutes (going backwards)
        if total_minutes < 0:
            new_hours = (HOURS_PER_DAY + new_hours) % HOURS_PER_DAY
            new_minutes = (MINUTES_PER_HOUR + new_minutes) % MINUTES_PER_HOUR
        
        return Time(hours=new_hours, minutes=new_minutes)
    
    def add_duration_minutes(self, total_duration_minutes: int) -> tuple[Time, int]:
        """
        Add a duration in minutes to this time.
        
        Args:
            total_duration_minutes: Total duration in minutes (can be large)
            
        Returns:
            Tuple of (new Time, number of days passed)
        """
        total_minutes = (
            self.hours * MINUTES_PER_HOUR + self.minutes + total_duration_minutes
        )
        
        days_passed = total_minutes // (HOURS_PER_DAY * MINUTES_PER_HOUR)
        remaining_minutes = total_minutes % (HOURS_PER_DAY * MINUTES_PER_HOUR)
        
        new_hours = remaining_minutes // MINUTES_PER_HOUR
        new_minutes = remaining_minutes % MINUTES_PER_HOUR
        
        return (Time(hours=new_hours, minutes=new_minutes), days_passed)
    
    def format_minutes(self) -> str:
        """
        Format minutes as two-digit string.
        
        Returns:
            Minutes as zero-padded two-digit string
        """
        return f"{self.minutes:02d}"
    
    def __str__(self) -> str:
        """Return string representation in 24-hour format."""
        return f"{self.hours:02d}:{self.minutes:02d}"


def _parse_time_string(time_str: str) -> tuple[int, int, TimePeriod]:
    """
    Parse a time string in format "HH:MM AM/PM".
    
    Args:
        time_str: Time string in format "HH:MM AM" or "HH:MM PM"
        
    Returns:
        Tuple of (hours, minutes, period)
        
    Raises:
        ValueError: If time string format is invalid
    """
    parts = time_str.strip().split()
    
    if len(parts) != 2:
        raise ValueError(
            f"Invalid time format. Expected 'HH:MM AM/PM', got: {time_str!r}"
        )
    
    time_part, period_str = parts
    
    try:
        period = TimePeriod(period_str.upper())
    except ValueError:
        raise ValueError(
            f"Invalid period. Must be 'AM' or 'PM', got: {period_str!r}"
        ) from None
    
    try:
        hours_str, minutes_str = time_part.split(':')
        hours = int(hours_str)
        minutes = int(minutes_str)
    except ValueError as e:
        raise ValueError(
            f"Invalid time format. Expected 'HH:MM', got: {time_part!r}"
        ) from e
    
    if not (1 <= hours <= 12):
        raise ValueError(f"Hours must be between 1 and 12, got: {hours}")
    if not (0 <= minutes < MINUTES_PER_HOUR):
        raise ValueError(
            f"Minutes must be between 0 and {MINUTES_PER_HOUR - 1}, got: {minutes}"
        )
    
    return (hours, minutes, period)


def _parse_duration_string(duration_str: str) -> tuple[int, int]:
    """
    Parse a duration string in format "HH:MM".
    
    Args:
        duration_str: Duration string in format "HH:MM"
        
    Returns:
        Tuple of (total_hours, total_minutes) - can exceed 24 hours
        
    Raises:
        ValueError: If duration string format is invalid
    """
    try:
        hours_str, minutes_str = duration_str.strip().split(':')
        hours = int(hours_str)
        minutes = int(minutes_str)
    except ValueError as e:
        raise ValueError(
            f"Invalid duration format. Expected 'HH:MM', got: {duration_str!r}"
        ) from e
    
    if hours < 0:
        raise ValueError(f"Duration hours cannot be negative, got: {hours}")
    if not (0 <= minutes < MINUTES_PER_HOUR):
        raise ValueError(
            f"Duration minutes must be between 0 and {MINUTES_PER_HOUR - 1}, "
            f"got: {minutes}"
        )
    
    return (hours, minutes)


def _convert_to_24_hour(hours: int, minutes: int, period: TimePeriod) -> Time:
    """
    Convert 12-hour format to 24-hour format.
    
    Args:
        hours: Hours in 12-hour format (1-12)
        minutes: Minutes (0-59)
        period: AM or PM
        
    Returns:
        Time object in 24-hour format
    """
    # Convert to 24-hour format
    if period == TimePeriod.AM:
        if hours == MIDNIGHT_HOUR:
            hours_24 = 0
        else:
            hours_24 = hours
    else:  # PM
        if hours == MIDNIGHT_HOUR:
            hours_24 = MIDNIGHT_HOUR
        else:
            hours_24 = hours + HOURS_FOR_PM
    
    return Time(hours=hours_24, minutes=minutes)


def _format_days_message(days_passed: int) -> str:
    """
    Format message about days passed.
    
    Args:
        days_passed: Number of days that have passed
        
    Returns:
        Formatted string message (empty if no days passed)
    """
    if days_passed == 0:
        return ''
    elif days_passed == 1:
        return ' (next day)'
    else:
        return f' ({days_passed} days later)'


def _calculate_new_day_of_week(
    start_day: DayOfWeek | None,
    days_passed: int
) -> str:
    """
    Calculate the new day of week after adding days.
    
    Args:
        start_day: Starting day of week (None if not provided)
        days_passed: Number of days to add
        
    Returns:
        Formatted string with day of week (empty if start_day is None)
    """
    if start_day is None:
        return ''
    
    all_days = DayOfWeek.get_all_days()
    start_index = all_days.index(start_day)
    new_index = (start_index + days_passed) % len(all_days)
    new_day = all_days[new_index]
    
    return f', {new_day.value}'


def add_time(
    start: str,
    duration: str,
    day_of_week: str = ''
) -> str:
    """
    Add a duration to a start time and return the result.
    
    This function takes a start time in 12-hour format (AM/PM), adds a
    duration, and returns the new time with information about days passed
    and optionally the new day of week.
    
    Args:
        start: Start time in format "HH:MM AM" or "HH:MM PM"
        duration: Duration to add in format "HH:MM"
        day_of_week: Optional starting day of week (case-insensitive)
        
    Returns:
        Formatted string with new time, day of week (if provided),
        and days passed information
        
    Raises:
        ValueError: If input format is invalid
        
    Examples:
        >>> add_time('3:00 PM', '3:10')
        '6:10 PM'
        >>> add_time('11:30 AM', '2:32', 'Monday')
        '2:02 PM, Monday'
        >>> add_time('11:43 PM', '24:20', 'tuesday')
        '12:03 AM, Thursday (2 days later)'
        >>> add_time('2:59 AM', '24:00', 'saturDay')
        '2:59 AM, Sunday (next day)'
    """
    # Parse input
    start_hours, start_minutes, period = _parse_time_string(start)
    duration_hours, duration_minutes = _parse_duration_string(duration)
    
    # Convert start time to 24-hour format
    start_time = _convert_to_24_hour(start_hours, start_minutes, period)
    
    # Calculate total duration in minutes
    total_duration_minutes = duration_hours * MINUTES_PER_HOUR + duration_minutes
    
    # Add duration and calculate days passed
    new_time, days_passed = start_time.add_duration_minutes(total_duration_minutes)
    
    total_days_passed = days_passed
    
    # Convert back to 12-hour format
    hours_12, period_12 = new_time.to_12_hour_format()
    
    # Format minutes
    minutes_str = new_time.format_minutes()
    
    # Format day of week
    start_day = DayOfWeek.from_string(day_of_week) if day_of_week else None
    day_str = _calculate_new_day_of_week(start_day, total_days_passed)
    
    # Format days message
    days_message = _format_days_message(total_days_passed)
    
    # Combine all parts
    result = f"{hours_12}:{minutes_str} {period_12.value}{day_str}{days_message}"
    
    return result


def main() -> None:
    """Demonstrate the add_time function with various examples."""
    print("=" * 60)
    print("Time Addition Examples")
    print("=" * 60)
    
    # Example 1: Basic addition
    result1 = add_time('3:00 PM', '3:10')
    print(f"\nExample 1: add_time('3:00 PM', '3:10')")
    print(f"Result: {result1}")
    
    # Example 2: With day of week
    result2 = add_time('11:30 AM', '2:32', 'Monday')
    print(f"\nExample 2: add_time('11:30 AM', '2:32', 'Monday')")
    print(f"Result: {result2}")
    
    # Example 3: Multiple days
    result3 = add_time('11:43 PM', '24:20', 'tuesday')
    print(f"\nExample 3: add_time('11:43 PM', '24:20', 'tuesday')")
    print(f"Result: {result3}")
    
    # Example 4: Original test case
    result4 = add_time('2:59 AM', '24:00', 'saturDay')
    print(f"\nExample 4: add_time('2:59 AM', '24:00', 'saturDay')")
    print(f"Result: {result4}")
    
    # Example 5: Next day
    result5 = add_time('8:16 PM', '466:02', 'tuesday')
    print(f"\nExample 5: add_time('8:16 PM', '466:02', 'tuesday')")
    print(f"Result: {result5}")


if __name__ == '__main__':
    main()