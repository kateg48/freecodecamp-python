"""
Module for geometric shape calculations and visualization.

This module provides classes for working with rectangles and squares,
including area, perimeter, diagonal calculations, and ASCII art visualization.
"""

from __future__ import annotations

from typing import Final, Protocol, runtime_checkable
import math


# Constants
MAX_PICTURE_DIMENSION: Final[int] = 50
PICTURE_CHAR: Final[str] = "*"
PERIMETER_MULTIPLIER: Final[int] = 2


@runtime_checkable
class Shape(Protocol):
    """
    Protocol for geometric shapes with width and height properties.
    
    This protocol defines the interface that shapes must implement
    to be used with Rectangle methods like get_amount_inside().
    """
    @property
    def width(self) -> float:
        """Get the width of the shape."""
        ...
    
    @property
    def height(self) -> float:
        """Get the height of the shape."""
        ...


class Rectangle:
    """
    Represents a rectangle with width and height.
    
    This class provides methods for calculating geometric properties
    (area, perimeter, diagonal) and generating ASCII art representations.
    
    Attributes:
        width: Width of the rectangle (must be positive)
        height: Height of the rectangle (must be positive)
    
    Examples:
        >>> rect = Rectangle(10, 5)
        >>> rect.area
        50
        >>> rect.perimeter
        30
        >>> rect.diagonal
        11.180339887498949
    """
    
    __slots__ = ("__width", "__height")
    
    def __init__(self, width: float, height: float) -> None:
        """
        Initialize a rectangle with given dimensions.
        
        Args:
            width: Width of the rectangle (must be positive)
            height: Height of the rectangle (must be positive)
            
        Raises:
            ValueError: If width or height is not positive
        """
        if width <= 0:
            raise ValueError(f"Width must be positive, got {width}")
        if height <= 0:
            raise ValueError(f"Height must be positive, got {height}")
        
        self.__width = float(width)
        self.__height = float(height)
    
    @property
    def width(self) -> float:
        """Get the width of the rectangle."""
        return self.__width
    
    @width.setter
    def width(self, value: float) -> None:
        """
        Set the width of the rectangle.
        
        Args:
            value: New width (must be positive)
            
        Raises:
            ValueError: If value is not positive
        """
        if value <= 0:
            raise ValueError(f"Width must be positive, got {value}")
        self.__width = float(value)
    
    @property
    def height(self) -> float:
        """Get the height of the rectangle."""
        return self.__height
    
    @height.setter
    def height(self, value: float) -> None:
        """
        Set the height of the rectangle.
        
        Args:
            value: New height (must be positive)
            
        Raises:
            ValueError: If value is not positive
        """
        if value <= 0:
            raise ValueError(f"Height must be positive, got {value}")
        self.__height = float(value)
    
    @property
    def area(self) -> float:
        """
        Calculate the area of the rectangle.
        
        Returns:
            Area (width × height)
        """
        return self.width * self.height
    
    @property
    def perimeter(self) -> float:
        """
        Calculate the perimeter of the rectangle.
        
        Returns:
            Perimeter (2 × width + 2 × height)
        """
        return PERIMETER_MULTIPLIER * (self.width + self.height)
    
    @property
    def diagonal(self) -> float:
        """
        Calculate the diagonal length of the rectangle.
        
        Uses the Pythagorean theorem: diagonal = √(width² + height²)
        
        Returns:
            Diagonal length
        """
        return math.sqrt(self.width ** 2 + self.height ** 2)
    
    def get_picture(self) -> str:
        """
        Generate an ASCII art representation of the rectangle.
        
        The rectangle is drawn using asterisks (*). If either dimension
        exceeds the maximum allowed size, returns an error message.
        
        Returns:
            Multi-line string representing the rectangle, or error message
            if dimensions are too large
        """
        if self.height > MAX_PICTURE_DIMENSION or self.width > MAX_PICTURE_DIMENSION:
            return "Too big for picture."
        
        lines = [PICTURE_CHAR * int(self.width) for _ in range(int(self.height))]
        return "\n".join(lines) + "\n"
    
    def get_amount_inside(self, shape: Shape) -> int:
        """
        Calculate how many instances of another shape can fit inside this rectangle.
        
        This method calculates how many times a smaller shape can fit inside
        this rectangle without rotation or overlap.
        
        Args:
            shape: Another shape with width and height properties
            
        Returns:
            Number of shapes that can fit inside (integer division)
            
        Raises:
            TypeError: If shape doesn't have width and height properties
        """
        if not isinstance(shape, Shape):
            raise TypeError(
                f"Shape must have width and height properties, "
                f"got {type(shape)}"
            )
        
        width_fit = int(self.width // shape.width)
        height_fit = int(self.height // shape.height)
        
        return width_fit * height_fit
    
    # Legacy methods for backward compatibility
    def get_area(self) -> float:
        """Legacy method: use .area property instead."""
        return self.area
    
    def get_perimeter(self) -> float:
        """Legacy method: use .perimeter property instead."""
        return self.perimeter
    
    def get_diagonal(self) -> float:
        """Legacy method: use .diagonal property instead."""
        return self.diagonal
    
    def set_width(self, width: float) -> None:
        """Legacy method: use .width property setter instead."""
        self.width = width
    
    def set_height(self, height: float) -> None:
        """Legacy method: use .height property setter instead."""
        self.height = height
    
    def __str__(self) -> str:
        """Return human-readable string representation."""
        return f"Rectangle(width={self.width}, height={self.height})"
    
    def __repr__(self) -> str:
        """Return developer-friendly string representation."""
        return f"{self.__class__.__name__}(width={self.width}, height={self.height})"


class Square(Rectangle):
    """
    Represents a square (special case of rectangle with equal sides).
    
    A square is a rectangle where width equals height. Changing any
    dimension automatically updates the other to maintain square shape.
    
    Attributes:
        side: Length of each side of the square
    
    Examples:
        >>> sq = Square(5)
        >>> sq.side
        5.0
        >>> sq.area
        25.0
        >>> sq.width = 10
        >>> sq.height  # Automatically updated
        10.0
    """
    
    def __init__(self, side: float) -> None:
        """
        Initialize a square with given side length.
        
        Args:
            side: Length of each side (must be positive)
            
        Raises:
            ValueError: If side is not positive
        """
        if side <= 0:
            raise ValueError(f"Side length must be positive, got {side}")
        
        super().__init__(side, side)
    
    @property
    def side(self) -> float:
        """
        Get the side length of the square.
        
        Returns:
            Side length (same as width and height)
        """
        return self.width
    
    def _set_both_dimensions(self, value: float) -> None:
        """
        Internal method to set both width and height simultaneously.
        
        Args:
            value: New dimension value (must be positive)
        """
        object.__setattr__(self, '_Rectangle__width', float(value))
        object.__setattr__(self, '_Rectangle__height', float(value))
    
    @side.setter
    def side(self, value: float) -> None:
        """
        Set the side length of the square.
        
        This updates both width and height to maintain square shape.
        
        Args:
            value: New side length (must be positive)
            
        Raises:
            ValueError: If value is not positive
        """
        if value <= 0:
            raise ValueError(f"Side length must be positive, got {value}")
        self._set_both_dimensions(value)
    
    @Rectangle.width.setter
    def width(self, value: float) -> None:
        """
        Set the width, automatically updating height to maintain square shape.
        
        Args:
            value: New width (must be positive)
            
        Raises:
            ValueError: If value is not positive
        """
        if value <= 0:
            raise ValueError(f"Width must be positive, got {value}")
        self._set_both_dimensions(value)
    
    @Rectangle.height.setter
    def height(self, value: float) -> None:
        """
        Set the height, automatically updating width to maintain square shape.
        
        Args:
            value: New height (must be positive)
            
        Raises:
            ValueError: If value is not positive
        """
        if value <= 0:
            raise ValueError(f"Height must be positive, got {value}")
        self._set_both_dimensions(value)
    
    # Legacy methods for backward compatibility
    def set_side(self, side: float) -> None:
        """Legacy method: use .side property setter instead."""
        self.side = side
    
    def __str__(self) -> str:
        """Return human-readable string representation."""
        return f"Square(side={self.side})"
    
    def __repr__(self) -> str:
        """Return developer-friendly string representation."""
        return f"{self.__class__.__name__}(side={self.side})"


def main() -> None:
    """Demonstrate rectangle and square functionality."""
    print("=" * 60)
    print("Rectangle and Square Examples")
    print("=" * 60)
    
    # Rectangle examples
    print("\n" + "-" * 60)
    print("Rectangle Examples:")
    print("-" * 60)
    
    rect = Rectangle(10, 5)
    print(f"Created rectangle: {rect}")
    print(f"Area: {rect.area}")
    print(f"Perimeter: {rect.perimeter}")
    
    rect.height = 4
    print(f"\nAfter setting height to 4:")
    print(f"Rectangle: {rect}")
    print(f"Perimeter: {rect.perimeter}")
    print(f"\nPicture:")
    print(rect.get_picture())
    
    # Square examples
    print("\n" + "-" * 60)
    print("Square Examples:")
    print("-" * 60)
    
    sq = Square(9)
    print(f"Created square: {sq}")
    print(f"Area: {sq.area}")
    
    sq.side = 5
    print(f"\nAfter setting side to 5:")
    print(f"Square: {sq}")
    print(f"Diagonal: {sq.diagonal:.2f}")
    print(f"\nPicture:")
    print(sq.get_picture())
    
    # Amount inside example
    print("\n" + "-" * 60)
    print("Amount Inside Example:")
    print("-" * 60)
    
    rect.height = 15
    rect.width = 10
    print(f"Rectangle: {rect}")
    print(f"Square: {sq}")
    print(f"Number of squares that fit inside rectangle: {rect.get_amount_inside(sq)}")


if __name__ == '__main__':
    main()