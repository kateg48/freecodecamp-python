"""
Module for probability experiments with colored balls.

This module provides functionality for simulating drawing balls from a hat
and calculating probabilities of specific outcomes using Monte Carlo methods.
"""

from __future__ import annotations

import copy
import random
from collections import Counter
from typing import Final


class Hat:
    """
    Represents a hat containing colored balls for probability experiments.
    
    The hat can contain multiple balls of different colors. Balls can be
    drawn from the hat without replacement, modifying the hat's contents.
    
    Attributes:
        contents: List of ball colors currently in the hat
        
    Examples:
        >>> hat = Hat(red=5, blue=3, green=2)
        >>> len(hat.contents)
        10
        >>> drawn = hat.draw(3)
        >>> len(drawn)
        3
        >>> len(hat.contents)
        7
    """
    
    def __init__(self, **balls: int) -> None:
        """
        Initialize a hat with specified number of balls of each color.
        
        Args:
            **balls: Keyword arguments where keys are color names and
                    values are the count of balls of that color
                    
        Raises:
            ValueError: If any count is negative or zero
            
        Examples:
            >>> hat = Hat(red=5, blue=3)
            >>> hat = Hat(red=5, blue=3, green=2)
        """
        if not balls:
            raise ValueError("Hat must contain at least one ball")
        
        self.contents: list[str] = []
        
        for color, count in balls.items():
            if not isinstance(count, int):
                raise TypeError(
                    f"Ball count must be an integer, got {type(count)} for color '{color}'"
                )
            if count <= 0:
                raise ValueError(
                    f"Ball count must be positive, got {count} for color '{color}'"
                )
            if not isinstance(color, str) or not color.strip():
                raise ValueError(f"Color name must be a non-empty string, got {color!r}")
            
            # Add balls of this color to the hat
            self.contents.extend([color] * count)
    
    def draw(self, num_balls: int) -> list[str]:
        """
        Draw a specified number of balls from the hat without replacement.
        
        Balls are drawn randomly and removed from the hat. If more balls
        are requested than available, all remaining balls are returned.
        
        Args:
            num_balls: Number of balls to draw (must be non-negative)
            
        Returns:
            List of drawn ball colors (order may vary)
            
        Raises:
            ValueError: If num_balls is negative
            
        Examples:
            >>> hat = Hat(red=5, blue=3)
            >>> drawn = hat.draw(3)
            >>> len(drawn)
            3
            >>> len(hat.contents)
            5
        """
        if num_balls < 0:
            raise ValueError(f"Number of balls to draw must be non-negative, got {num_balls}")
        
        # If requesting more or equal to available, return all
        if num_balls >= len(self.contents):
            drawn = self.contents.copy()
            self.contents.clear()
            return drawn
        
        # Draw balls randomly without replacement
        drawn: list[str] = []
        for _ in range(num_balls):
            # Random index from remaining balls
            index = random.randint(0, len(self.contents) - 1)
            drawn.append(self.contents.pop(index))
        
        return drawn
    
    def __repr__(self) -> str:
        """Return developer-friendly string representation."""
        ball_counts = Counter(self.contents)
        counts_str = ", ".join(f"{color}={count}" for color, count in sorted(ball_counts.items()))
        return f"{self.__class__.__name__}({counts_str})"
    
    def __str__(self) -> str:
        """Return human-readable string representation."""
        total = len(self.contents)
        ball_counts = Counter(self.contents)
        return f"Hat with {total} balls: {dict(ball_counts)}"


def _check_experiment_requirements(
    drawn_balls: Counter[str],
    expected_balls: dict[str, int]
) -> bool:
    """
    Check if drawn balls meet the expected requirements.
    
    Args:
        drawn_balls: Counter of drawn ball colors
        expected_balls: Dictionary mapping colors to required counts
        
    Returns:
        True if all requirements are met, False otherwise
    """
    return all(
        drawn_balls.get(color, 0) >= required_count
        for color, required_count in expected_balls.items()
    )


def experiment(
    hat: Hat,
    expected_balls: dict[str, int],
    num_balls_drawn: int,
    num_experiments: int
) -> float:
    """
    Conduct a series of experiments to estimate probability.
    
    This function performs Monte Carlo simulation by repeatedly drawing
    balls from a hat and checking if the results meet specified criteria.
    The probability is estimated as the ratio of successful experiments
    to total experiments.
    
    Args:
        hat: Hat instance containing balls
        expected_balls: Dictionary mapping ball colors to minimum
                       required counts in the drawn sample
        num_balls_drawn: Number of balls to draw in each experiment
        num_experiments: Number of experiments to perform
        
    Returns:
        Estimated probability (float between 0.0 and 1.0)
        
    Raises:
        ValueError: If any parameter is invalid
        TypeError: If hat is not a Hat instance
        
    Examples:
        >>> hat = Hat(red=5, blue=3, green=2)
        >>> probability = experiment(
        ...     hat=hat,
        ...     expected_balls={"red": 2, "blue": 1},
        ...     num_balls_drawn=4,
        ...     num_experiments=1000
        ... )
        >>> 0 <= probability <= 1
        True
    """
    # Validate inputs
    if not isinstance(hat, Hat):
        raise TypeError(f"hat must be a Hat instance, got {type(hat)}")
    
    if not isinstance(expected_balls, dict):
        raise TypeError(
            f"expected_balls must be a dictionary, got {type(expected_balls)}"
        )
    
    if not expected_balls:
        raise ValueError("expected_balls cannot be empty")
    
    if not all(isinstance(count, int) and count > 0 for count in expected_balls.values()):
        raise ValueError("All expected ball counts must be positive integers")
    
    if num_balls_drawn < 0:
        raise ValueError(
            f"num_balls_drawn must be non-negative, got {num_balls_drawn}"
        )
    
    if num_experiments <= 0:
        raise ValueError(
            f"num_experiments must be positive, got {num_experiments}"
        )
    
    # Check if request is feasible
    total_expected = sum(expected_balls.values())
    if num_balls_drawn < total_expected:
        # Impossible to meet requirements
        return 0.0
    
    # Perform experiments
    successful_experiments = 0
    
    for _ in range(num_experiments):
        # Create a copy of the hat for this experiment
        hat_copy = copy.deepcopy(hat)
        
        # Draw balls
        drawn_balls_list = hat_copy.draw(num_balls_drawn)
        
        # Count drawn balls by color
        drawn_balls_counter = Counter(drawn_balls_list)
        
        # Check if requirements are met
        if _check_experiment_requirements(drawn_balls_counter, expected_balls):
            successful_experiments += 1
    
    # Calculate and return probability
    return successful_experiments / num_experiments


def main() -> None:
    """Demonstrate the probability experiment functionality."""
    print("=" * 60)
    print("Probability Experiment Examples")
    print("=" * 60)
    
    # Example 1: Basic experiment
    print("\n" + "-" * 60)
    print("Example 1: Drawing balls from a hat")
    print("-" * 60)
    
    hat = Hat(red=5, blue=3, green=2)
    print(f"Created hat: {hat}")
    print(f"Total balls: {len(hat.contents)}")
    
    # Draw some balls
    drawn = hat.draw(3)
    print(f"\nDrew 3 balls: {drawn}")
    print(f"Remaining balls: {len(hat.contents)}")
    
    # Example 2: Probability experiment
    print("\n" + "-" * 60)
    print("Example 2: Probability experiment")
    print("-" * 60)
    
    hat2 = Hat(red=5, blue=3, green=2)
    print(f"Starting hat: {hat2}")
    
    probability = experiment(
        hat=hat2,
        expected_balls={"red": 2, "blue": 1},
        num_balls_drawn=4,
        num_experiments=1000
    )
    
    print(f"\nProbability of drawing at least 2 red and 1 blue")
    print(f"when drawing 4 balls: {probability:.4f} ({probability*100:.2f}%)")
    
    # Example 3: More complex experiment
    print("\n" + "-" * 60)
    print("Example 3: Complex probability experiment")
    print("-" * 60)
    
    hat3 = Hat(red=10, blue=10, green=10)
    print(f"Starting hat: {hat3}")
    
    probability2 = experiment(
        hat=hat3,
        expected_balls={"red": 3, "blue": 2, "green": 1},
        num_balls_drawn=6,
        num_experiments=2000
    )
    
    print(f"\nProbability of drawing at least 3 red, 2 blue, and 1 green")
    print(f"when drawing 6 balls: {probability2:.4f} ({probability2*100:.2f}%)")


if __name__ == '__main__':
    main()