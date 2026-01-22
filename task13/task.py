"""
Module for solving and analyzing polynomial equations.

This module provides classes for working with linear and quadratic equations,
including solving, analysis, and formatted output.
"""

from abc import ABC, abstractmethod
from enum import Enum
from typing import Any, TypedDict
import re


class EquationType(str, Enum):
    """Types of equations supported by the module."""
    LINEAR = 'Linear Equation'
    QUADRATIC = 'Quadratic Equation'


class LinearAnalysis(TypedDict):
    """Analysis results for linear equations."""
    slope: float
    intercept: float


class QuadraticAnalysis(TypedDict):
    """Analysis results for quadratic equations."""
    x: float
    y: float
    min_max: str
    concavity: str


class Equation(ABC):
    """
    Abstract base class for polynomial equations.
    
    This class provides the foundation for different types of equations,
    handling coefficient validation, string representation, and defining
    the interface for solving and analysis.
    
    Attributes:
        degree: Degree of the polynomial equation
        type: Type of the equation
        coefficients: Dictionary mapping degree to coefficient value
    """
    
    degree: int
    type: EquationType
    
    def __init__(self, *args: float) -> None:
        """
        Initialize an equation with coefficients.
        
        Coefficients are provided in descending order of degree.
        For example, for ax² + bx + c = 0, provide (a, b, c).
        
        Args:
            *args: Coefficients in descending order of degree
            
        Raises:
            TypeError: If wrong number of arguments or invalid types
            ValueError: If highest degree coefficient is zero
        """
        expected_count = self.degree + 1
        if expected_count != len(args):
            raise TypeError(
                f"'{self.__class__.__name__}' object takes {expected_count} "
                f"positional arguments but {len(args)} were given"
            )
        
        if any(not isinstance(arg, (int, float)) for arg in args):
            raise TypeError("Coefficients must be of type 'int' or 'float'")
        
        if args[0] == 0:
            raise ValueError(
                "Highest degree coefficient must be different from zero"
            )
        
        # Store coefficients in a dictionary: {degree: coefficient}
        self.coefficients: dict[int, float] = {
            (len(args) - n - 1): float(arg) 
            for n, arg in enumerate(args)
        }
    
    def __init_subclass__(cls, **kwargs: Any) -> None:
        """
        Validate subclass attributes during class creation.
        
        Ensures that all subclasses define required 'degree' and 'type' attributes.
        """
        super().__init_subclass__(**kwargs)
        
        if not hasattr(cls, "degree"):
            raise AttributeError(
                f"Cannot create '{cls.__name__}' class: "
                f"missing required attribute 'degree'"
            )
        
        if not hasattr(cls, "type"):
            raise AttributeError(
                f"Cannot create '{cls.__name__}' class: "
                f"missing required attribute 'type'"
            )
    
    def __str__(self) -> str:
        """
        Return string representation of the equation.
        
        Returns:
            Formatted equation string (e.g., "2x + 3 = 0")
        """
        terms: list[str] = []
        
        # Iterate coefficients in descending order of degree
        for degree in sorted(self.coefficients.keys(), reverse=True):
            coefficient = self.coefficients[degree]
            
            if coefficient == 0:
                continue
            
            if degree == 0:
                terms.append(f'{coefficient:+}')
            elif degree == 1:
                terms.append(f'{coefficient:+}x')
            else:
                terms.append(f"{coefficient:+}x**{degree}")
        
        equation_string = ' '.join(terms) + ' = 0'
        # Remove leading '+' and simplify '1x' to 'x'
        result = re.sub(r"(?<!\d)1(?=x)", "", equation_string.strip("+"))
        return result
    
    @abstractmethod
    def solve(self) -> list[float]:
        """
        Solve the equation.
        
        Returns:
            List of real roots (solutions) of the equation
        """
        pass
    
    @abstractmethod
    def analyze(self) -> LinearAnalysis | QuadraticAnalysis:
        """
        Analyze the equation properties.
        
        Returns:
            Dictionary containing analysis results specific to equation type
        """
        pass


class LinearEquation(Equation):
    """
    Represents a linear equation of the form ax + b = 0.
    
    A linear equation has degree 1 and can be written as y = mx + c,
    where m is the slope and c is the y-intercept.
    
    Examples:
        >>> eq = LinearEquation(2, 3)
        >>> print(eq)
        2x + 3 = 0
        >>> eq.solve()
        [-1.5]
    """
    
    degree = 1
    type = EquationType.LINEAR
    
    def solve(self) -> list[float]:
        """
        Solve the linear equation ax + b = 0.
        
        Solution: x = -b/a
        
        Returns:
            List containing the single solution
        """
        a = self.coefficients[1]  # coefficient of x
        b = self.coefficients[0]  # constant term
        x = -b / a
        return [x]
    
    def analyze(self) -> LinearAnalysis:
        """
        Analyze linear equation properties.
        
        Returns:
            Dictionary with 'slope' and 'intercept' keys
        """
        slope = self.coefficients[1]  # coefficient of x
        intercept = self.coefficients[0]  # constant term
        
        return LinearAnalysis(
            slope=slope,
            intercept=intercept
        )


class QuadraticEquation(Equation):
    """
    Represents a quadratic equation of the form ax² + bx + c = 0.
    
    A quadratic equation has degree 2 and can have 0, 1, or 2 real roots
    depending on the discriminant (delta = b² - 4ac).
    
    Examples:
        >>> eq = QuadraticEquation(1, -5, 6)
        >>> print(eq)
        x**2 -5x + 6 = 0
        >>> eq.solve()
        [3.0, 2.0]
    """
    
    degree = 2
    type = EquationType.QUADRATIC
    
    def __init__(self, *args: float) -> None:
        """
        Initialize a quadratic equation and calculate discriminant.
        
        Args:
            *args: Three coefficients (a, b, c) for ax² + bx + c = 0
        """
        super().__init__(*args)
        a = self.coefficients[2]  # coefficient of x²
        b = self.coefficients[1]  # coefficient of x
        c = self.coefficients[0]  # constant term
        self.delta: float = b**2 - 4 * a * c
    
    def solve(self) -> list[float]:
        """
        Solve the quadratic equation using the quadratic formula.
        
        Solutions depend on the discriminant:
        - delta < 0: No real roots
        - delta = 0: One real root (repeated)
        - delta > 0: Two distinct real roots
        
        Returns:
            List of real roots (empty if no real roots exist)
        """
        if self.delta < 0:
            return []
        
        a = self.coefficients[2]  # coefficient of x²
        b = self.coefficients[1]  # coefficient of x
        
        sqrt_delta = self.delta ** 0.5
        denominator = 2 * a
        
        x1 = (-b + sqrt_delta) / denominator
        x2 = (-b - sqrt_delta) / denominator
        
        if self.delta == 0:
            return [x1]
        
        return [x1, x2]
    
    def analyze(self) -> QuadraticAnalysis:
        """
        Analyze quadratic equation properties.
        
        Calculates the vertex (extrema point) and determines concavity
        based on the sign of the leading coefficient.
        
        Returns:
            Dictionary with 'x', 'y', 'min_max', and 'concavity' keys
        """
        a = self.coefficients[2]  # coefficient of x²
        b = self.coefficients[1]  # coefficient of x
        c = self.coefficients[0]  # constant term
        
        # Vertex coordinates
        x_vertex = -b / (2 * a)
        y_vertex = a * x_vertex**2 + b * x_vertex + c
        
        # Determine concavity and extrema type
        if a > 0:
            concavity = 'upwards'
            min_max = 'min'
        else:
            concavity = 'downwards'
            min_max = 'max'
        
        return QuadraticAnalysis(
            x=x_vertex,
            y=y_vertex,
            min_max=min_max,
            concavity=concavity
        )


def solver(equation: Equation) -> str:
    """
    Solve and analyze an equation with formatted output.
    
    This function provides a comprehensive solution report including:
    - Equation type and representation
    - Solutions (roots)
    - Analysis details (slope/intercept for linear, vertex for quadratic)
    
    Args:
        equation: An Equation instance to solve and analyze
        
    Returns:
        Formatted string containing solution and analysis
        
    Raises:
        TypeError: If argument is not an Equation instance
        
    Examples:
        >>> eq = LinearEquation(2, 3)
        >>> print(solver(eq))
        # Formatted output with solution and analysis
    """
    if not isinstance(equation, Equation):
        raise TypeError("Argument must be an Equation object")
    
    output_lines: list[str] = []
    
    # Header
    output_lines.append(f'\n{equation.type.value:-^24}')
    output_lines.append(f'\n{equation!s:^24}\n')
    
    # Solutions section
    output_lines.append(f'{"Solutions":-^24}\n')
    results = equation.solve()
    
    match results:
        case []:
            result_list = ['No real roots']
        case [x]:
            result_list = [f'x = {x:+.3f}']
        case [x1, x2]:
            result_list = [f'x1 = {x1:+.3f}', f'x2 = {x2:+.3f}']
        case _:
            # Handle cases with more than 2 roots (future extension)
            result_list = [f'x{i+1} = {x:+.3f}' for i, x in enumerate(results)]
    
    for result in result_list:
        output_lines.append(f'{result:^24}\n')
    
    # Details section
    output_lines.append(f'\n{"Details":-^24}\n')
    details = equation.analyze()
    
    match details:
        case {'slope': slope, 'intercept': intercept}:
            details_list = [
                f'slope = {slope:>16.3f}',
                f'y-intercept = {intercept:>10.3f}'
            ]
        case {'x': x, 'y': y, 'min_max': min_max, 'concavity': concavity}:
            coord = f'({x:.3f}, {y:.3f})'
            details_list = [
                f'concavity = {concavity:>11}',
                f'{min_max} = {coord:>18}'
            ]
        case _:
            details_list = [f'{k} = {v}' for k, v in details.items()]
    
    for detail in details_list:
        output_lines.append(f'{detail}\n')
    
    return ''.join(output_lines)


def main() -> None:
    """Demonstrate equation solving functionality."""
    # Linear equation example
    lin_eq = LinearEquation(2, 3)
    print("=" * 50)
    print("Linear Equation Example:")
    print("=" * 50)
    print(solver(lin_eq))
    
    # Quadratic equation examples
    print("\n" + "=" * 50)
    print("Quadratic Equation Examples:")
    print("=" * 50)
    
    # Example 1: Perfect square (one root)
    quadr_eq1 = QuadraticEquation(1, 2, 1)
    print(solver(quadr_eq1))
    
    # Example 2: Two distinct roots
    quadr_eq2 = QuadraticEquation(1, -5, 6)
    print(solver(quadr_eq2))
    
    # Example 3: No real roots
    quadr_eq3 = QuadraticEquation(1, 1, 1)
    print(solver(quadr_eq3))


if __name__ == '__main__':
    main()