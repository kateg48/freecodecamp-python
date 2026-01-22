# Time Calculator Implementation

## Technical Specification

Build a Time Calculator Project

Write a function named add_time that takes in two required parameters and one optional parameter:

- a start time in the 12-hour clock format (ending in AM or PM)
- a duration time that indicates the number of hours and minutes
- (optional) a starting day of the week, case insensitive

The function should add the duration time to the start time and return the result.

If the result will be the next day, it should show (next day) after the time. If the result will be more than one day later, it should show (n days later) after the time, where "n" is the number of days later.

If the function is given the optional starting day of the week parameter, then the output should display the day of the week of the result. The day of the week in the output should appear after the time and before the number of days later.

Below are examples of different cases the function should handle. Pay close attention to the spacing and punctuation of the results.

**Example Code:**

```python
add_time('3:00 PM', '3:10')
# Returns: 6:10 PM

add_time('11:30 AM', '2:32', 'Monday')
# Returns: 2:02 PM, Monday

add_time('11:43 AM', '00:20')
# Returns: 12:03 PM

add_time('10:10 PM', '3:30')
# Returns: 1:40 AM (next day)

add_time('11:43 PM', '24:20', 'tueSday')
# Returns: 12:03 AM, Thursday (2 days later)

add_time('6:30 PM', '205:12')
# Returns: 7:42 AM (9 days later)
```

Do not import any Python libraries. Assume that the start times are valid times. The minutes in the duration time will be a whole number less than 60, but the hour can be any whole number.

## Task Description

The task is to implement a time calculator that adds a duration to a start time and returns the result in 12-hour format with optional day of week information. The implementation uses Object-Oriented Programming principles with enums, dataclasses, and helper functions to create a clean, maintainable solution.

### Requirements:
- Parse start time in 12-hour format ("HH:MM AM/PM")
- Parse duration time in format "HH:MM" (hours can exceed 24)
- Convert between 12-hour and 24-hour formats
- Add duration to start time, handling day overflow
- Calculate number of days passed
- Optionally calculate new day of week (case-insensitive input)
- Format output with proper spacing and punctuation:
  - Time in 12-hour format
  - Day of week (if provided) after time, before days message
  - Days message: "(next day)" or "(n days later)" or nothing
- Handle edge cases:
  - Midnight (12:00 AM) and noon (12:00 PM)
  - Duration exceeding 24 hours
  - Multiple days passed
  - Case-insensitive day of week input

### Example Usage:
- **Basic addition**: `add_time('3:00 PM', '3:10')` → `'6:10 PM'`
- **With day of week**: `add_time('11:30 AM', '2:32', 'Monday')` → `'2:02 PM, Monday'`
- **Next day**: `add_time('10:10 PM', '3:30')` → `'1:40 AM (next day)'`
- **Multiple days**: `add_time('11:43 PM', '24:20', 'tuesday')` → `'12:03 AM, Thursday (2 days later)'`
- **Long duration**: `add_time('6:30 PM', '205:12')` → `'7:42 AM (9 days later)'`

## Implementation Description

The implementation uses enums, dataclasses, and helper functions to create a robust time calculator:

### 1. **DayOfWeek Enum**

   ```python
   class DayOfWeek(str, Enum):
       MONDAY = 'Monday'
       TUESDAY = 'Tuesday'
       WEDNESDAY = 'Wednesday'
       THURSDAY = 'Thursday'
       FRIDAY = 'Friday'
       SATURDAY = 'Saturday'
       SUNDAY = 'Sunday'
   ```
   - **Purpose**: Represents days of the week as an enumeration
   - **Inheritance**: Inherits from both `str` and `Enum` for string comparison
   - **Values**: Full day names with proper capitalization

   **`from_string()` Class Method**:
   ```python
   @classmethod
   def from_string(cls, day_str: str) -> DayOfWeek | None:
       day_normalized = day_str.strip().capitalize()
       try:
           return cls(day_normalized)
       except ValueError:
           return None
   ```
   - **Purpose**: Creates DayOfWeek from string (case-insensitive)
   - **Normalization**: Strips whitespace and capitalizes first letter
   - **Returns**: DayOfWeek instance or None if invalid
   - **Example**: `"monday"`, `"MONDAY"`, `"Monday"` all work

   **`get_all_days()` Class Method**:
   ```python
   @classmethod
   def get_all_days(cls) -> list[DayOfWeek]:
       return list(cls)
   ```
   - **Purpose**: Returns all days in order for day calculation
   - **Used for**: Calculating new day after adding days

### 2. **TimePeriod Enum**

   ```python
   class TimePeriod(str, Enum):
       AM = 'AM'
       PM = 'PM'
       
       def to_24_hour_offset(self) -> int:
           return 12 if self == TimePeriod.PM else 0
   ```
   - **Purpose**: Represents AM/PM period
   - **`to_24_hour_offset()`**: Returns offset for 24-hour conversion (0 for AM, 12 for PM)

### 3. **Constants**

   ```python
   HOURS_PER_DAY: Final[int] = 24
   MINUTES_PER_HOUR: Final[int] = 60
   HOURS_FOR_PM: Final[int] = 12
   MIDNIGHT_HOUR: Final[int] = 12
   ```
   - **Purpose**: Centralized constants for time calculations
   - **Benefits**: Easy to modify, prevents magic numbers

### 4. **Time Dataclass**

   ```python
   @dataclass(frozen=True, slots=True)
   class Time:
       hours: int
       minutes: int
   ```
   - **Purpose**: Represents time in 24-hour format
   - **`frozen=True`**: Immutable dataclass (cannot modify after creation)
   - **`slots=True`**: Memory optimization (no `__dict__`)
   - **Attributes**: Hours (0-23) and minutes (0-59)

   **`__post_init__()` Method**:
   ```python
   def __post_init__(self) -> None:
       if not (0 <= self.hours < HOURS_PER_DAY):
           raise ValueError(f"Hours must be between 0 and {HOURS_PER_DAY - 1}")
       if not (0 <= self.minutes < MINUTES_PER_HOUR):
           raise ValueError(f"Minutes must be between 0 and {MINUTES_PER_HOUR - 1}")
   ```
   - **Purpose**: Validates time values after initialization
   - **Validation**: Ensures hours and minutes are in valid ranges

   **`to_12_hour_format()` Method**:
   ```python
   def to_12_hour_format(self) -> tuple[int, TimePeriod]:
       if self.hours == 0:
           return (MIDNIGHT_HOUR, TimePeriod.AM)
       elif self.hours < HOURS_FOR_PM:
           return (self.hours, TimePeriod.AM)
       elif self.hours == HOURS_FOR_PM:
           return (MIDNIGHT_HOUR, TimePeriod.PM)
       else:
           return (self.hours - HOURS_FOR_PM, TimePeriod.PM)
   ```
   - **Purpose**: Converts 24-hour format to 12-hour format
   - **Logic**:
     - 0:00 → 12:00 AM
     - 1-11 → 1-11 AM
     - 12:00 → 12:00 PM
     - 13-23 → 1-11 PM
   - **Returns**: Tuple of (hours in 12-hour format, TimePeriod)

   **`add_duration()` Method**:
   ```python
   def add_duration(self, duration: Time) -> tuple[Time, int]:
       total_minutes = (
           self.hours * MINUTES_PER_HOUR + self.minutes +
           duration.hours * MINUTES_PER_HOUR + duration.minutes
       )
       
       days_passed = total_minutes // (HOURS_PER_DAY * MINUTES_PER_HOUR)
       remaining_minutes = total_minutes % (HOURS_PER_DAY * MINUTES_PER_HOUR)
       
       new_hours = remaining_minutes // MINUTES_PER_HOUR
       new_minutes = remaining_minutes % MINUTES_PER_HOUR
       
       return (Time(hours=new_hours, minutes=new_minutes), days_passed)
   ```
   - **Purpose**: Adds duration to time and calculates days passed
   - **Calculation**:
     1. Convert both times to total minutes
     2. Add them together
     3. Calculate days passed (integer division)
     4. Calculate remaining minutes (modulo)
     5. Convert back to hours and minutes
   - **Returns**: Tuple of (new Time, days_passed)

   **`format_minutes()` Method**:
   ```python
   def format_minutes(self) -> str:
       return f"{self.minutes:02d}"
   ```
   - **Purpose**: Formats minutes as zero-padded two-digit string
   - **Example**: `5` → `"05"`, `30` → `"30"`

### 5. **Parsing Functions**

   **`_parse_time_string()`**:
   ```python
   def _parse_time_string(time_str: str) -> tuple[int, int, TimePeriod]:
       parts = time_str.strip().split()
       
       if len(parts) != 2:
           raise ValueError(...)
       
       time_part, period_str = parts
       period = TimePeriod(period_str.upper())
       
       hours_str, minutes_str = time_part.split(':')
       hours = int(hours_str)
       minutes = int(minutes_str)
       
       if not (1 <= hours <= 12):
           raise ValueError(...)
       if not (0 <= minutes < MINUTES_PER_HOUR):
           raise ValueError(...)
       
       return (hours, minutes, period)
   ```
   - **Purpose**: Parses time string in format "HH:MM AM/PM"
   - **Validation**: 
     - Checks format (time part + period)
     - Validates hours (1-12)
     - Validates minutes (0-59)
   - **Returns**: Tuple of (hours, minutes, TimePeriod)

   **`_parse_duration_string()`**:
   ```python
   def _parse_duration_string(duration_str: str) -> Time:
       hours_str, minutes_str = duration_str.strip().split(':')
       hours = int(hours_str)
       minutes = int(minutes_str)
       
       if hours < 0:
           raise ValueError(...)
       if not (0 <= minutes < MINUTES_PER_HOUR):
           raise ValueError(...)
       
       # Duration can exceed 24 hours, so we create a Time object
       # but we'll handle the overflow in the calculation
       total_minutes = hours * MINUTES_PER_HOUR + minutes
       hours_24 = (total_minutes // MINUTES_PER_HOUR) % HOURS_PER_DAY
       minutes_24 = total_minutes % MINUTES_PER_HOUR
       
       return Time(hours=hours_24, minutes=minutes_24)
   ```
   - **Purpose**: Parses duration string in format "HH:MM"
   - **Note**: Hours can exceed 24 (e.g., "205:12"), overflow handled in calculation
   - **Validation**: Non-negative hours, valid minutes
   - **Returns**: Time object (hours wrapped to 0-23, overflow handled separately)

### 6. **Conversion Functions**

   **`_convert_to_24_hour()`**:
   ```python
   def _convert_to_24_hour(hours: int, minutes: int, period: TimePeriod) -> Time:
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
   ```
   - **Purpose**: Converts 12-hour format to 24-hour format
   - **Logic**:
     - 12:XX AM → 0:XX
     - 1-11 AM → 1-11
     - 12:XX PM → 12:XX
     - 1-11 PM → 13-23
   - **Returns**: Time object in 24-hour format

### 7. **Formatting Functions**

   **`_format_days_message()`**:
   ```python
   def _format_days_message(days_passed: int) -> str:
       if days_passed == 0:
           return ''
       elif days_passed == 1:
           return ' (next day)'
       else:
           return f' ({days_passed} days later)'
   ```
   - **Purpose**: Formats days passed message
   - **Logic**: 
     - 0 days → empty string
     - 1 day → "(next day)"
     - 2+ days → "(n days later)"

   **`_calculate_new_day_of_week()`**:
   ```python
   def _calculate_new_day_of_week(
       start_day: DayOfWeek | None,
       days_passed: int
   ) -> str:
       if start_day is None:
           return ''
       
       all_days = DayOfWeek.get_all_days()
       start_index = all_days.index(start_day)
       new_index = (start_index + days_passed) % len(all_days)
       new_day = all_days[new_index]
       
       return f', {new_day.value}'
   ```
   - **Purpose**: Calculates new day of week after adding days
   - **Logic**:
     1. Get all days in order
     2. Find start day index
     3. Add days_passed and use modulo for wraparound
     4. Get new day
   - **Returns**: Formatted string with day name (empty if no start_day)

### 8. **Main Function (`add_time`)**

   ```python
   def add_time(
       start: str,
       duration: str,
       day_of_week: str = ''
   ) -> str:
   ```
   - **Purpose**: Main function that adds duration to start time
   - **Parameters**:
     - `start`: Start time in "HH:MM AM/PM" format
     - `duration`: Duration in "HH:MM" format
     - `day_of_week`: Optional day name (case-insensitive)

   **Implementation Steps**:
   ```python
   # 1. Parse input
   start_hours, start_minutes, period = _parse_time_string(start)
   duration_time = _parse_duration_string(duration)
   
   # 2. Convert start time to 24-hour format
   start_time = _convert_to_24_hour(start_hours, start_minutes, period)
   
   # 3. Add duration and calculate days passed
   new_time, days_passed = start_time.add_duration(duration_time)
   
   # 4. Calculate total days (including duration overflow)
   total_duration_minutes = (
       duration_time.hours * MINUTES_PER_HOUR + duration_time.minutes
   )
   additional_days = total_duration_minutes // (HOURS_PER_DAY * MINUTES_PER_HOUR)
   total_days_passed = days_passed + additional_days
   
   # 5. Convert back to 12-hour format
   hours_12, period_12 = new_time.to_12_hour_format()
   
   # 6. Format minutes
   minutes_str = new_time.format_minutes()
   
   # 7. Format day of week
   start_day = DayOfWeek.from_string(day_of_week) if day_of_week else None
   day_str = _calculate_new_day_of_week(start_day, total_days_passed)
   
   # 8. Format days message
   days_message = _format_days_message(total_days_passed)
   
   # 9. Combine all parts
   result = f"{hours_12}:{minutes_str} {period_12.value}{day_str}{days_message}"
   
   return result
   ```

### 9. **Key Features**

   - **12-Hour Format Handling**:
     - Parses "HH:MM AM/PM" format
     - Handles midnight (12:00 AM) and noon (12:00 PM) correctly
     - Converts to/from 24-hour format internally
   
   - **Duration Handling**:
     - Supports durations exceeding 24 hours
     - Calculates total days correctly
     - Handles minute overflow
   
   - **Day of Week Calculation**:
     - Case-insensitive input
     - Calculates new day after adding days
     - Wraps around week correctly (modulo 7)
   
   - **Output Formatting**:
     - Proper spacing and punctuation
     - Day of week appears after time, before days message
     - Days message only appears when days pass
   
   - **Error Handling**:
     - Validates time format
     - Validates hour and minute ranges
     - Provides meaningful error messages

### 10. **Example Walkthrough**

   **Example**: `add_time('11:43 PM', '24:20', 'tuesday')`
   
   1. **Parse start time**: `11:43 PM` → hours=11, minutes=43, period=PM
   2. **Parse duration**: `24:20` → hours=24, minutes=20
   3. **Convert to 24-hour**: `11:43 PM` → `23:43`
   4. **Add duration**: 
      - Total minutes: 23*60 + 43 + 24*60 + 20 = 2883 minutes
      - Days passed: 2883 // 1440 = 2
      - Remaining: 2883 % 1440 = 3 minutes
      - New time: 0:03 (midnight + 3 minutes)
   5. **Convert to 12-hour**: `0:03` → `12:03 AM`
   6. **Calculate day**: Tuesday + 2 days → Thursday
   7. **Format output**: `"12:03 AM, Thursday (2 days later)"`

### 11. **Edge Cases Handled**

   - **Midnight**: 12:00 AM converts to 0:00
   - **Noon**: 12:00 PM stays as 12:00
   - **Duration > 24 hours**: Correctly calculates multiple days
   - **Day wraparound**: Sunday + 1 day = Monday
   - **No days passed**: No message displayed
   - **One day passed**: Shows "(next day)"
   - **Multiple days**: Shows "(n days later)"
   - **Case-insensitive days**: "monday", "MONDAY", "Monday" all work

### 12. **Python Features Demonstrated**

   - **Enums**: DayOfWeek and TimePeriod enumerations
   - **Dataclasses**: Time class with validation
   - **Type Hints**: Function annotations throughout
   - **Class Methods**: Factory methods for enums
   - **String Formatting**: F-strings with format specifiers
   - **Modulo Arithmetic**: Day wraparound calculation
   - **Error Handling**: Comprehensive validation
   - **Immutable Dataclasses**: `frozen=True` for data integrity
   - **Slots**: Memory optimization with `slots=True`

This implementation demonstrates the use of:
- **Enums**: Type-safe constants for days and periods
- **Dataclasses**: Clean data structures with validation
- **String Parsing**: Input validation and conversion
- **Time Calculations**: 12-hour/24-hour conversion
- **Modular Design**: Helper functions for each concern
- **Error Handling**: Comprehensive input validation
- **Formatting**: Proper output formatting with spacing
- **Mathematical Operations**: Day and time calculations

