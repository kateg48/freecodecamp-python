# Arithmetic Formatter Implementation

## Technical Specification

Build an Arithmetic Formatter Project

Students in primary school often arrange arithmetic problems vertically to make them easier to solve. For example, "235 + 52" becomes:

```
  235
+  52
-----
```

Finish the arithmetic_arranger function that receives a list of strings which are arithmetic problems, and returns the problems arranged vertically and side-by-side. The function should optionally take a second argument. When the second argument is set to True, the answers should be displayed.

### Example

**Function Call:**
```python
arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"])
```

**Output:**
```
   32      3801      45      123
+ 698    -    2    + 43    +  49
-----    ------    ----    -----
```

**Function Call:**
```python
arithmetic_arranger(["32 + 8", "1 - 3801", "9999 + 9999", "523 - 49"], True)
```

**Output:**
```
  32         1      9999      523
+  8    - 3801    + 9999    -  49
----    ------    ------    -----
  40     -3800     19998      474
```

### Rules

The function will return the correct conversion if the supplied problems are properly formatted, otherwise, it will return a string that describes an error that is meaningful to the user.

**Situations that will return an error:**

- If there are too many problems supplied to the function. The limit is five, anything more will return: `'Error: Too many problems.'`
- The appropriate operators the function will accept are addition and subtraction. Multiplication and division will return an error. Other operators not mentioned in this bullet point will not need to be tested. The error returned will be: `"Error: Operator must be '+' or '-'."`
- Each number (operand) should only contain digits. Otherwise, the function will return: `'Error: Numbers must only contain digits.'`
- Each operand (aka number on each side of the operator) has a max of four digits in width. Otherwise, the error string returned will be: `'Error: Numbers cannot be more than four digits.'`

**If the user supplied the correct format of problems, the conversion you return will follow these rules:**

- There should be a single space between the operator and the longest of the two operands, the operator will be on the same line as the second operand, both operands will be in the same order as provided (the first will be the top one and the second will be the bottom).
- Numbers should be right-aligned.
- There should be four spaces between each problem.
- There should be dashes at the bottom of each problem. The dashes should run along the entire length of each problem individually. (The example above shows what this should look like.)

## Task Description

The task is to implement an arithmetic formatter that takes a list of arithmetic problem strings and formats them vertically in a side-by-side layout, similar to how students write arithmetic problems in school. The implementation uses Object-Oriented Programming principles with dataclasses and enums to create a clean, maintainable solution.

### Requirements:
- Parse arithmetic problem strings in the format "number1 operator number2"
- Support addition (+) and subtraction (-) operations only
- Format problems vertically with proper alignment
- Display multiple problems side-by-side with 4 spaces between them
- Optionally display answers when requested
- Validate input according to strict rules:
  - Maximum 5 problems at once
  - Only digits allowed in numbers
  - Maximum 4 digits per number
  - Only '+' and '-' operators allowed
- Return meaningful error messages for invalid input
- Right-align all numbers
- Calculate and display results when answers are requested

### Example Usage:
- **Input**: `["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]`
- **Output**: 
  ```
     32      3801      45      123
  + 698    -    2    + 43    +  49
  -----    ------    ----    -----
  ```

- **Input with answers**: `["32 + 8", "1 - 3801", "9999 + 9999", "523 - 49"], True`
- **Output**: 
  ```
    32         1      9999      523
  +  8    - 3801    + 9999    -  49
  ----    ------    ------    -----
    40     -3800     19998      474
  ```

## Implementation Description

The implementation uses Object-Oriented Programming with dataclasses, enums, and type hints to create a well-structured, maintainable solution:

### 1. **Module Structure and Imports**

   ```python
   from dataclasses import dataclass
   from enum import Enum
   from typing import Literal
   ```
   - **`dataclass`**: Used to create data classes with automatic `__init__`, `__repr__`, and other methods
   - **`Enum`**: Used to define valid arithmetic operators
   - **`typing`**: Provides type hints for better code documentation and IDE support

### 2. **ArithmeticOperator Enum**

   ```python
   class ArithmeticOperator(str, Enum):
       """Supported arithmetic operators."""
       ADDITION = '+'
       SUBTRACTION = '-'
   ```
   - **Purpose**: Defines valid arithmetic operators as an enumeration
   - **Inheritance**: Inherits from both `str` and `Enum` to allow string comparison and enum behavior
   - **Values**: Only addition and subtraction are supported
   - **Benefits**: Type safety, prevents typos, makes code more readable

### 3. **Constants**

   ```python
   MAX_PROBLEMS_COUNT: int = 5
   MAX_NUMBER_DIGITS: int = 4
   SPACING_BETWEEN_PROBLEMS: str = "    "  # 4 spaces
   OPERATOR_SPACE_WIDTH: int = 2  # operator + space
   ```
   - **`MAX_PROBLEMS_COUNT`**: Maximum number of problems that can be formatted at once
   - **`MAX_NUMBER_DIGITS`**: Maximum number of digits allowed per operand
   - **`SPACING_BETWEEN_PROBLEMS`**: Spacing between side-by-side problems (4 spaces)
   - **`OPERATOR_SPACE_WIDTH`**: Width occupied by operator and space (2 characters)
   - **Benefits**: Centralized configuration, easy to modify, improves maintainability

### 4. **ArithmeticProblem Dataclass**

   ```python
   @dataclass(frozen=True)
   class ArithmeticProblem:
       num1: int
       num2: int
       operator: ArithmeticOperator
   ```
   - **Purpose**: Represents a parsed arithmetic problem
   - **`@dataclass(frozen=True)`**: Creates an immutable dataclass (cannot be modified after creation)
   - **Attributes**:
     - `num1`: First operand (integer)
     - `num2`: Second operand (integer)
     - `operator`: Arithmetic operator (enum value)
   - **Benefits**: Type safety, immutability prevents accidental modification, clean structure

   **Methods:**

   **`calculate() -> int`**:
   ```python
   def calculate(self) -> int:
       match self.operator:
           case ArithmeticOperator.ADDITION:
               return self.num1 + self.num2
           case ArithmeticOperator.SUBTRACTION:
               return self.num1 - self.num2
           case _:
               raise ValueError(f"Unsupported operator: {self.operator}")
   ```
   - **Purpose**: Calculates the result of the arithmetic operation
   - **Match statement**: Uses Python 3.10+ structural pattern matching
   - **Returns**: Integer result of the calculation
   - **Error handling**: Raises ValueError for unsupported operators (defensive programming)

   **`get_width() -> int`**:
   ```python
   def get_width(self) -> int:
       max_num_length = max(len(str(self.num1)), len(str(self.num2)))
       return max_num_length + OPERATOR_SPACE_WIDTH
   ```
   - **Purpose**: Calculates the column width needed for formatting
   - **Logic**: Finds the longest number, adds space for operator and spacing
   - **Returns**: Total width needed for proper alignment
   - **Used for**: Right-aligning numbers and drawing dashes

### 5. **FormattedProblem Dataclass**

   ```python
   @dataclass(frozen=True)
   class FormattedProblem:
       first_line: str
       second_line: str
       dash_line: str
       answer_line: str | None = None
   ```
   - **Purpose**: Stores the formatted lines for a single problem
   - **Attributes**:
     - `first_line`: Top line with first number (right-aligned)
     - `second_line`: Second line with operator and second number
     - `dash_line`: Separator line with dashes
     - `answer_line`: Optional answer line (None if answers not shown)
   - **Benefits**: Encapsulates formatting result, makes combination logic cleaner

### 6. **Custom Exception**

   ```python
   class ArithmeticArrangerError(Exception):
       """Base exception for formatting errors."""
       pass
   ```
   - **Purpose**: Custom exception class for arithmetic formatter errors
   - **Benefits**: Allows catching only formatter-specific errors, improves error handling clarity

### 7. **Problem Parsing (`_parse_problem`)**

   ```python
   def _parse_problem(problem: str) -> ArithmeticProblem:
       parts = problem.split()
       
       if len(parts) != 3:
           raise ArithmeticArrangerError("Error: Invalid problem format.")
       
       num1_str, operator_str, num2_str = parts
   ```
   - **Purpose**: Converts a problem string into an `ArithmeticProblem` object
   - **Input validation**: Checks that problem has exactly 3 parts (number, operator, number)
   - **Tuple unpacking**: Extracts the three parts after splitting

   **Operator Validation**:
   ```python
   try:
       operator = ArithmeticOperator(operator_str)
   except ValueError:
       raise ArithmeticArrangerError("Error: Operator must be '+' or '-'.")
   ```
   - Uses enum constructor to validate operator
   - Raises custom exception if operator is invalid

   **Number Validation**:
   ```python
   if not (num1_str.isdigit() and num2_str.isdigit()):
       raise ArithmeticArrangerError("Error: Numbers must only contain digits.")
   
   if len(num1_str) > MAX_NUMBER_DIGITS or len(num2_str) > MAX_NUMBER_DIGITS:
       raise ArithmeticArrangerError("Error: Numbers cannot be more than four digits.")
   ```
   - **`isdigit()`**: Checks that strings contain only digits
   - **Length check**: Validates maximum digit count
   - **Returns**: Validated `ArithmeticProblem` object

### 8. **Problem Formatting (`_format_problem`)**

   ```python
   def _format_problem(problem: ArithmeticProblem, show_answer: bool = False) -> FormattedProblem:
       width = problem.get_width()
       
       first_line = str(problem.num1).rjust(width)
       second_line = f"{problem.operator.value}{str(problem.num2).rjust(width - 1)}"
       dash_line = "-" * width
   ```
   - **Purpose**: Formats a problem into display lines
   - **Width calculation**: Uses `get_width()` to determine column width
   - **`rjust()`**: Right-aligns numbers by padding with spaces on the left
   - **Second line**: Operator + right-aligned second number (width - 1 for operator space)
   - **Dash line**: Creates separator line with dashes matching the width

   **Answer Line**:
   ```python
   answer_line = None
   if show_answer:
       answer = problem.calculate()
       answer_line = str(answer).rjust(width)
   ```
   - **Conditional formatting**: Only creates answer line if requested
   - **Calculation**: Uses `calculate()` method to get result
   - **Formatting**: Right-aligns answer to match problem width
   - **Returns**: `FormattedProblem` object with all formatted lines

### 9. **Combining Problems (`_combine_formatted_problems`)**

   ```python
   def _combine_formatted_problems(
       formatted_problems: list[FormattedProblem]
   ) -> str:
       first_lines = [prob.first_line for prob in formatted_problems]
       second_lines = [prob.second_line for prob in formatted_problems]
       dash_lines = [prob.dash_line for prob in formatted_problems]
   ```
   - **Purpose**: Combines multiple formatted problems into a single multiline string
   - **List comprehensions**: Extracts each line type from all problems
   - **Horizontal combination**: Joins lines with spacing between problems

   **Line Assembly**:
   ```python
   lines = [
       SPACING_BETWEEN_PROBLEMS.join(first_lines),
       SPACING_BETWEEN_PROBLEMS.join(second_lines),
       SPACING_BETWEEN_PROBLEMS.join(dash_lines)
   ]
   ```
   - Creates three main lines by joining corresponding lines from all problems
   - Uses `SPACING_BETWEEN_PROBLEMS` constant (4 spaces) as separator

   **Answer Lines**:
   ```python
   if formatted_problems[0].answer_line is not None:
       answer_lines = [prob.answer_line for prob in formatted_problems]
       lines.append(SPACING_BETWEEN_PROBLEMS.join(answer_lines))
   ```
   - Checks if answers should be included (checks first problem as indicator)
   - Adds answer line if present
   - **Returns**: Multiline string with all problems side-by-side

### 10. **Main Function (`arithmetic_arranger`)**

   ```python
   def arithmetic_arranger(
       problems: list[str], 
       show_answers: bool = False
   ) -> str:
   ```
   - **Purpose**: Main entry point for formatting arithmetic problems
   - **Parameters**:
     - `problems`: List of problem strings
     - `show_answers`: Optional flag to display answers (default: False)
   - **Returns**: Formatted multiline string or error message

   **Validation**:
   ```python
   if len(problems) > MAX_PROBLEMS_COUNT:
       return "Error: Too many problems."
   
   if not problems:
       return ""
   ```
   - Checks problem count limit
   - Handles empty input gracefully

   **Processing Pipeline**:
   ```python
   try:
       # Parse and validate all problems
       parsed_problems = [_parse_problem(problem) for problem in problems]
       
       # Format all problems
       formatted_problems = [
           _format_problem(problem, show_answers) 
           for problem in parsed_problems
       ]
       
       # Combine into final string
       return _combine_formatted_problems(formatted_problems)
       
   except ArithmeticArrangerError as e:
       return str(e)
   ```
   - **List comprehensions**: Efficiently processes all problems
   - **Pipeline**: Parse → Format → Combine
   - **Error handling**: Catches custom exceptions and returns error message
   - **Separation of concerns**: Each step is handled by a dedicated function

### 11. **Key Features**

   - **Object-Oriented Design**: 
     - Uses dataclasses for clean data structures
     - Enums for type-safe operator handling
     - Encapsulation of problem data and operations
   
   - **Type Safety**:
     - Type hints throughout the code
     - Enum prevents invalid operators
     - Dataclasses ensure correct structure
   
   - **Error Handling**:
     - Custom exception class
     - Comprehensive input validation
     - Meaningful error messages
     - Graceful error returns
   
   - **Code Organization**:
     - Separation of concerns (parse, format, combine)
     - Helper functions with single responsibilities
     - Constants for configuration
     - Clear function names and documentation
   
   - **Pythonic Code**:
     - List comprehensions for efficient processing
     - Match statements for pattern matching
     - F-strings for formatting
     - Dataclasses for data structures

### 12. **Algorithm Flow**

   1. **Input Validation**: Check problem count and empty input
   2. **Parse Problems**: Convert strings to `ArithmeticProblem` objects
      - Validate format (3 parts)
      - Validate operator (enum check)
      - Validate numbers (digits only, max length)
   3. **Format Problems**: Convert to `FormattedProblem` objects
      - Calculate width for each problem
      - Right-align numbers
      - Create dash lines
      - Optionally calculate and format answers
   4. **Combine Problems**: Merge into single multiline string
      - Extract lines from all problems
      - Join horizontally with spacing
      - Add answer line if requested
   5. **Return Result**: Formatted string or error message

### 13. **Formatting Details**

   **Width Calculation**:
   - Finds maximum length of the two numbers
   - Adds 2 for operator and space
   - Example: "32" and "698" → max(2, 3) + 2 = 5 width

   **Right Alignment**:
   - Uses `str.rjust(width)` to pad with spaces on the left
   - Ensures all numbers align to the right edge
   - Example: `"32".rjust(5)` → `"   32"`

   **Operator Placement**:
   - Operator on same line as second number
   - Single space between operator and number
   - Example: `"+ 698"` (operator + space + number)

   **Spacing Between Problems**:
   - Exactly 4 spaces between each problem
   - Maintains consistent horizontal spacing
   - Example: `"   32" + "    " + "3801"`

### 14. **Edge Cases Handled**

   - **Empty input**: Returns empty string
   - **Too many problems**: Returns error message
   - **Invalid format**: Detects and reports format errors
   - **Invalid operators**: Validates against enum
   - **Non-digit numbers**: Checks with `isdigit()`
   - **Too many digits**: Validates length
   - **Negative results**: Handled correctly in subtraction
   - **Large numbers**: Works up to 4 digits per number

### 15. **Python Features Demonstrated**

   - **Dataclasses**: `@dataclass` decorator for data structures
   - **Enums**: `Enum` class for type-safe constants
   - **Type Hints**: Function annotations for better documentation
   - **Match Statements**: Structural pattern matching (Python 3.10+)
   - **List Comprehensions**: Efficient list processing
   - **F-strings**: String formatting
   - **String Methods**: `rjust()`, `isdigit()`, `split()`, `join()`
   - **Custom Exceptions**: User-defined exception classes
   - **Optional Types**: `str | None` for optional values
   - **Immutable Dataclasses**: `frozen=True` for data integrity

### 16. **Code Quality Features**

   - **Documentation**: Docstrings for all classes and functions
   - **Type Safety**: Type hints throughout
   - **Immutability**: Frozen dataclasses prevent accidental modification
   - **Single Responsibility**: Each function has one clear purpose
   - **Error Handling**: Comprehensive validation and error messages
   - **Constants**: Centralized configuration values
   - **Readability**: Clear naming and structure
   - **Maintainability**: Easy to extend and modify

This implementation demonstrates the use of:
- **Classes and Objects**: Dataclasses and enums for structured data
- **Type Hints**: Type annotations for better code documentation
- **Error Handling**: Custom exceptions and validation
- **String Manipulation**: Formatting, alignment, and joining
- **List Comprehensions**: Efficient data processing
- **Pattern Matching**: Match statements for control flow
- **Modular Design**: Separation of concerns with helper functions
- **Data Structures**: Using dataclasses for clean data representation
- **Constants**: Centralized configuration management
- **Algorithm Design**: Multi-step processing pipeline


