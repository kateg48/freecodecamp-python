"""
Module for formatting arithmetic problems in vertical format.

This module provides functionality for beautiful display of arithmetic
problems in the style of school exercises.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Final, Protocol, runtime_checkable


class ArithmeticOperator(str, Enum):
    """
    Supported arithmetic operators.
    
    This enum represents the valid arithmetic operations that can be
    performed on numbers in the arithmetic arranger.
    """
    ADDITION = '+'
    SUBTRACTION = '-'
    
    @classmethod
    def from_string(cls, value: str) -> ArithmeticOperator:
        """
        Create operator from string with validation.
        
        Args:
            value: String representation of operator
            
        Returns:
            ArithmeticOperator instance
            
        Raises:
            ValueError: If value is not a valid operator
        """
        try:
            return cls(value)
        except ValueError:
            valid_ops = ', '.join(op.value for op in cls)
            raise ValueError(
                f"Invalid operator '{value}'. Must be one of: {valid_ops}"
            ) from None


# Constants
MAX_PROBLEMS_COUNT: Final[int] = 5
MAX_NUMBER_DIGITS: Final[int] = 4
SPACING_BETWEEN_PROBLEMS: Final[str] = "    "  # 4 spaces
OPERATOR_SPACE_WIDTH: Final[int] = 2  # operator + space


@dataclass(frozen=True, slots=True)
class ArithmeticProblem:
    """
    Represents a single arithmetic problem.
    
    This immutable dataclass encapsulates an arithmetic operation
    with validation and calculation capabilities.
    
    Attributes:
        num1: First number (operand)
        num2: Second number (operand)
        operator: Arithmetic operator to apply
    
    Examples:
        >>> problem = ArithmeticProblem(10, 5, ArithmeticOperator.ADDITION)
        >>> problem.calculate()
        15
        >>> problem.get_width()
        4
    """
    num1: int
    num2: int
    operator: ArithmeticOperator
    
    def __post_init__(self) -> None:
        """Validate problem data after initialization."""
        if self.num1 < 0 or self.num2 < 0:
            raise ValueError("Numbers must be non-negative")
    
    def calculate(self) -> int:
        """
        Calculates the result of the arithmetic operation.
        
        Uses pattern matching for type-safe operation selection.
        
        Returns:
            Calculation result as integer
            
        Raises:
            ValueError: If operator is not supported
        """
        match self.operator:
            case ArithmeticOperator.ADDITION:
                return self.num1 + self.num2
            case ArithmeticOperator.SUBTRACTION:
                return self.num1 - self.num2
            case _:
                raise ValueError(
                    f"Unsupported operator: {self.operator}. "
                    f"Supported operators: {list(ArithmeticOperator)}"
                )
    
    def get_width(self) -> int:
        """
        Calculates the column width for formatting.
        
        The width is determined by the longest number plus space for
        the operator and spacing.
        
        Returns:
            Column width (including operator and spaces)
        """
        num1_length = len(str(self.num1))
        num2_length = len(str(self.num2))
        max_num_length = max(num1_length, num2_length)
        return max_num_length + OPERATOR_SPACE_WIDTH
    
    def __str__(self) -> str:
        """Return human-readable string representation."""
        return f"{self.num1} {self.operator.value} {self.num2}"


@dataclass(frozen=True, slots=True)
class FormattedProblem:
    """
    Represents formatted lines of a single problem for display.
    
    This immutable dataclass holds all the formatted strings needed
    to display a single arithmetic problem in vertical format.
    
    Attributes:
        first_line: Top line containing the first number (right-aligned)
        second_line: Second line containing operator and second number
        dash_line: Separator line made of dashes
        answer_line: Answer line (optional, only shown when requested)
    """
    first_line: str
    second_line: str
    dash_line: str
    answer_line: str | None = field(default=None, kw_only=True)
    
    def has_answer(self) -> bool:
        """Check if answer line is present."""
        return self.answer_line is not None
    
    def get_all_lines(self) -> list[str]:
        """
        Get all lines including answer if present.
        
        Returns:
            List of all formatted lines in order
        """
        lines = [self.first_line, self.second_line, self.dash_line]
        if self.has_answer():
            lines.append(self.answer_line)
        return lines


class ArithmeticArrangerError(Exception):
    """
    Base exception for arithmetic arranger errors.
    
    This exception is raised when there are issues with parsing,
    validating, or formatting arithmetic problems.
    """
    pass


class ValidationError(ArithmeticArrangerError):
    """Raised when input validation fails."""
    pass


class FormatError(ArithmeticArrangerError):
    """Raised when formatting operations fail."""
    pass


def _validate_number_string(num_str: str, field_name: str = "number") -> None:
    """
    Validate that a string represents a valid number.
    
    Args:
        num_str: String to validate
        field_name: Name of the field for error messages
        
    Raises:
        ValidationError: If validation fails
    """
    if not num_str:
        raise ValidationError(f"Error: {field_name} cannot be empty.")
    
    if not num_str.isdigit():
        raise ValidationError(
            f"Error: {field_name} '{num_str}' must only contain digits."
        )
    
    if len(num_str) > MAX_NUMBER_DIGITS:
        raise ValidationError(
            f"Error: {field_name} '{num_str}' cannot be more than "
            f"{MAX_NUMBER_DIGITS} digits."
        )


def _parse_problem(problem: str) -> ArithmeticProblem:
    """
    Parse a problem string into an ArithmeticProblem object.
    
    This function performs comprehensive validation and parsing of
    arithmetic problem strings in the format "number1 operator number2".
    
    Args:
        problem: Problem string in format "number1 operator number2"
        
    Returns:
        ArithmeticProblem object with validated data
        
    Raises:
        ValidationError: On invalid problem format or invalid data
        FormatError: On formatting issues
        
    Examples:
        >>> _parse_problem("32 + 698")
        ArithmeticProblem(num1=32, num2=698, operator=<ArithmeticOperator.ADDITION: '+'>)
    """
    if not problem or not problem.strip():
        raise ValidationError("Error: Problem string cannot be empty.")
    
    parts = problem.split()
    
    if len(parts) != 3:
        raise ValidationError(
            f"Error: Invalid problem format. Expected 'number operator number', "
            f"got {len(parts)} parts: {problem!r}"
        )
    
    num1_str, operator_str, num2_str = parts
    
    # Validate numbers
    _validate_number_string(num1_str, "First number")
    _validate_number_string(num2_str, "Second number")
    
    # Validate and parse operator
    try:
        operator = ArithmeticOperator.from_string(operator_str)
    except ValueError as e:
        raise ValidationError(f"Error: Operator must be '+' or '-'.") from e
    
    # Create and return problem object
    try:
        return ArithmeticProblem(
            num1=int(num1_str),
            num2=int(num2_str),
            operator=operator
        )
    except ValueError as e:
        raise ValidationError(f"Error: Invalid number format.") from e


def _format_problem(problem: ArithmeticProblem, show_answer: bool = False) -> FormattedProblem:
    """
    Format a problem into display lines for vertical presentation.
    
    This function creates all the formatted strings needed to display
    an arithmetic problem in the traditional vertical format used in
    school exercises.
    
    Args:
        problem: Arithmetic problem object to format
        show_answer: Whether to include the answer line
        
    Returns:
        FormattedProblem object with all formatted lines
        
    Examples:
        >>> problem = ArithmeticProblem(32, 698, ArithmeticOperator.ADDITION)
        >>> formatted = _format_problem(problem, show_answer=True)
        >>> formatted.first_line
        '  32'
    """
    width = problem.get_width()
    
    # Format first line (first number, right-aligned)
    first_line = str(problem.num1).rjust(width)
    
    # Format second line (operator + second number, right-aligned)
    num2_str = str(problem.num2).rjust(width - 1)
    second_line = f"{problem.operator.value}{num2_str}"
    
    # Format separator line
    dash_line = "-" * width
    
    # Format answer line if requested
    answer_line: str | None = None
    if show_answer:
        answer = problem.calculate()
        answer_line = str(answer).rjust(width)
    
    return FormattedProblem(
        first_line=first_line,
        second_line=second_line,
        dash_line=dash_line,
        answer_line=answer_line
    )


def _extract_line_type(
    formatted_problems: list[FormattedProblem],
    line_getter: Callable[[FormattedProblem], str]
) -> list[str]:
    """
    Extract a specific line type from all formatted problems.
    
    Args:
        formatted_problems: List of formatted problems
        line_getter: Function to extract the desired line from a problem
        
    Returns:
        List of lines from all problems
    """
    return [line_getter(prob) for prob in formatted_problems]


def _combine_formatted_problems(
    formatted_problems: list[FormattedProblem]
) -> str:
    """
    Combine formatted problems into a single multiline string.
    
    This function takes multiple formatted problems and arranges them
    horizontally with proper spacing, creating a side-by-side display.
    
    Args:
        formatted_problems: List of formatted problems to combine
        
    Returns:
        Multiline string with all problems arranged horizontally
        
    Raises:
        FormatError: If problems list is empty or inconsistent
        
    Examples:
        >>> problems = [
        ...     FormattedProblem("  32", "+698", "-----", " 730"),
        ...     FormattedProblem("3801", "-  2", "-----", "3799")
        ... ]
        >>> result = _combine_formatted_problems(problems)
        >>> "  32" in result
        True
    """
    if not formatted_problems:
        raise FormatError("Cannot combine empty list of problems")
    
    # Check if all problems have answers or none have answers
    has_answers = formatted_problems[0].has_answer()
    if not all(prob.has_answer() == has_answers for prob in formatted_problems):
        raise FormatError("Inconsistent answer presence in problems")
    
    # Extract each line type from all problems
    first_lines = _extract_line_type(
        formatted_problems,
        lambda p: p.first_line
    )
    second_lines = _extract_line_type(
        formatted_problems,
        lambda p: p.second_line
    )
    dash_lines = _extract_line_type(
        formatted_problems,
        lambda p: p.dash_line
    )
    
    # Combine lines horizontally
    combined_lines = [
        SPACING_BETWEEN_PROBLEMS.join(first_lines),
        SPACING_BETWEEN_PROBLEMS.join(second_lines),
        SPACING_BETWEEN_PROBLEMS.join(dash_lines)
    ]
    
    # Add answer line if all problems have answers
    if has_answers:
        answer_lines = _extract_line_type(
            formatted_problems,
            lambda p: p.answer_line or ""
        )
        combined_lines.append(SPACING_BETWEEN_PROBLEMS.join(answer_lines))
    
    return "\n".join(combined_lines)


def arithmetic_arranger(
    problems: list[str] | tuple[str, ...],
    show_answers: bool = False
) -> str:
    """
    Format a list of arithmetic problems in vertical format.
    
    This is the main public API function that takes a list of arithmetic
    problem strings and formats them into a beautiful vertical layout,
    similar to traditional school exercise sheets.
    
    The function performs comprehensive validation and error handling,
    returning error messages as strings when validation fails.
    
    Args:
        problems: List or tuple of problem strings in format
                 "number1 operator number2"
        show_answers: If True, includes answer lines below each problem
        
    Returns:
        Multiline string with formatted problems arranged horizontally,
        or error message string if validation fails
        
    Examples:
        >>> problems = ["32 + 698", "3801 - 2", "45 + 43", "123 + 49"]
        >>> result = arithmetic_arranger(problems)
        >>> print(result)
           32      3801      45      123
        + 698    -    2    + 43    +  49
        -----    ------    ----    -----
        
        >>> result_with_answers = arithmetic_arranger(problems, show_answers=True)
        >>> "730" in result_with_answers
        True
    """
    # Early validation: check problem count
    problem_count = len(problems)
    if problem_count > MAX_PROBLEMS_COUNT:
        return f"Error: Too many problems. Maximum is {MAX_PROBLEMS_COUNT}, got {problem_count}."
    
    if problem_count == 0:
        return ""
    
    try:
        # Parse all problems (validates each one)
        parsed_problems = list(map(_parse_problem, problems))
        
        # Format all problems
        formatted_problems = [
            _format_problem(problem, show_answers)
            for problem in parsed_problems
        ]
        
        # Combine into final output
        return _combine_formatted_problems(formatted_problems)
        
    except (ValidationError, FormatError) as e:
        # Return error message as string (API contract)
        return str(e)
    except Exception as e:
        # Catch-all for unexpected errors
        return f"Error: Unexpected error occurred: {type(e).__name__}: {e}"