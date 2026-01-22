"""
Module for vector operations in 2D and 3D space.

This module provides classes for working with vectors in Euclidean space,
supporting common vector operations such as addition, subtraction, scalar
multiplication, dot product, and cross product (for 3D vectors).
"""

from functools import total_ordering
from typing import Any, Protocol, runtime_checkable


@runtime_checkable
class Numeric(Protocol):
    """Protocol for numeric types that can be used in vector operations."""
    pass


@total_ordering
class R2Vector:
    """
    Represents a 2D vector in Euclidean space.
    
    This class provides vector operations for 2-dimensional vectors,
    including addition, subtraction, scalar multiplication, dot product,
    and comparison operations based on vector magnitude.
    
    Attributes:
        x: X-component of the vector
        y: Y-component of the vector
    
    Examples:
        >>> v1 = R2Vector(x=1, y=2)
        >>> v2 = R2Vector(x=3, y=4)
        >>> v3 = v1 + v2
        >>> print(v3)
        (4, 6)
        >>> dot_product = v1 * v2
        >>> print(dot_product)
        11
    """
    
    def __init__(self, *, x: float, y: float) -> None:
        """
        Initialize a 2D vector.
        
        Args:
            x: X-component of the vector
            y: Y-component of the vector
        """
        self.x = float(x)
        self.y = float(y)
    
    @property
    def norm(self) -> float:
        """
        Calculate the Euclidean norm (magnitude) of the vector.
        
        Returns:
            The magnitude of the vector
        """
        return sum(val**2 for val in vars(self).values())**0.5
    
    def _get_components(self) -> tuple[float, ...]:
        """
        Get all vector components as a tuple.
        
        Returns:
            Tuple of vector components
        """
        return tuple(getattr(self, attr) for attr in sorted(vars(self)))
    
    def __str__(self) -> str:
        """
        Return string representation of the vector.
        
        Returns:
            String representation as a tuple
        """
        return str(self._get_components())
    
    def __repr__(self) -> str:
        """
        Return detailed string representation of the vector.
        
        Returns:
            String representation suitable for debugging
        """
        arg_list = [f'{key}={val}' for key, val in sorted(vars(self).items())]
        args = ', '.join(arg_list)
        return f'{self.__class__.__name__}({args})'
    
    def _check_type_compatibility(self, other: Any) -> bool:
        """
        Check if the other object is of the same type.
        
        Args:
            other: Object to check
            
        Returns:
            True if types are compatible, False otherwise
        """
        return isinstance(other, self.__class__)
    
    def __add__(self, other: Any) -> 'R2Vector':
        """
        Add two vectors component-wise.
        
        Args:
            other: Another vector of the same type
            
        Returns:
            New vector representing the sum
            
        Raises:
            TypeError: If other is not of the same type
        """
        if not self._check_type_compatibility(other):
            return NotImplemented
        kwargs = {attr: getattr(self, attr) + getattr(other, attr) 
                  for attr in vars(self)}
        return self.__class__(**kwargs)
    
    def __sub__(self, other: Any) -> 'R2Vector':
        """
        Subtract another vector from this vector component-wise.
        
        Args:
            other: Another vector of the same type
            
        Returns:
            New vector representing the difference
            
        Raises:
            TypeError: If other is not of the same type
        """
        if not self._check_type_compatibility(other):
            return NotImplemented
        kwargs = {attr: getattr(self, attr) - getattr(other, attr) 
                  for attr in vars(self)}
        return self.__class__(**kwargs)
    
    def __mul__(self, other: Any) -> Any:
        """
        Multiply vector by scalar or compute dot product with another vector.
        
        If other is a number (int or float), performs scalar multiplication.
        If other is a vector of the same type, computes dot product.
        
        Args:
            other: Scalar number or vector of the same type
            
        Returns:
            New vector (scalar multiplication) or float (dot product)
        """
        if isinstance(other, (int, float)):
            kwargs = {attr: getattr(self, attr) * other for attr in vars(self)}
            return self.__class__(**kwargs)
        elif self._check_type_compatibility(other):
            components = [getattr(self, attr) * getattr(other, attr) 
                         for attr in vars(self)]
            return sum(components)
        return NotImplemented
    
    def __rmul__(self, other: Any) -> 'R2Vector':
        """
        Right multiplication: allows scalar * vector.
        
        Args:
            other: Scalar number
            
        Returns:
            New vector scaled by the scalar
        """
        return self.__mul__(other)
    
    def __eq__(self, other: Any) -> bool:
        """
        Check if two vectors are equal (component-wise).
        
        Args:
            other: Another vector to compare
            
        Returns:
            True if all components are equal, False otherwise
        """
        if not self._check_type_compatibility(other):
            return NotImplemented
        return all(getattr(self, attr) == getattr(other, attr) 
                   for attr in vars(self))
    
    def __lt__(self, other: Any) -> bool:
        """
        Compare vectors by their magnitude (norm).
        
        Args:
            other: Another vector to compare
            
        Returns:
            True if this vector's magnitude is less than other's
        """
        if not self._check_type_compatibility(other):
            return NotImplemented
        return self.norm < other.norm
    
    def __hash__(self) -> int:
        """
        Compute hash of the vector.
        
        Returns:
            Hash value based on vector components
        """
        return hash(self._get_components())


class R3Vector(R2Vector):
    """
    Represents a 3D vector in Euclidean space.
    
    This class extends R2Vector to support 3-dimensional vectors and
    provides additional operations such as cross product.
    
    Attributes:
        x: X-component of the vector
        y: Y-component of the vector
        z: Z-component of the vector
    
    Examples:
        >>> v1 = R3Vector(x=1, y=0, z=0)
        >>> v2 = R3Vector(x=0, y=1, z=0)
        >>> cross = v1.cross(v2)
        >>> print(cross)
        (0.0, 0.0, 1.0)
    """
    
    def __init__(self, *, x: float, y: float, z: float) -> None:
        """
        Initialize a 3D vector.
        
        Args:
            x: X-component of the vector
            y: Y-component of the vector
            z: Z-component of the vector
        """
        super().__init__(x=x, y=y)
        self.z = float(z)
    
    def cross(self, other: 'R3Vector') -> 'R3Vector':
        """
        Compute the cross product (vector product) of two 3D vectors.
        
        The cross product returns a vector perpendicular to both input vectors,
        with magnitude equal to the area of the parallelogram they span.
        
        Args:
            other: Another R3Vector
            
        Returns:
            New R3Vector representing the cross product
            
        Raises:
            TypeError: If other is not an R3Vector
        """
        if not isinstance(other, R3Vector):
            return NotImplemented
        
        return self.__class__(
            x=self.y * other.z - self.z * other.y,
            y=self.z * other.x - self.x * other.z,
            z=self.x * other.y - self.y * other.x
        )


def main() -> None:
    """Demonstrate vector operations."""
    v1 = R3Vector(x=2, y=3, z=1)
    v2 = R3Vector(x=0.5, y=1.25, z=2)
    
    print(f'v1 = {v1}')
    print(f'v2 = {v2}')
    
    v3 = v1 + v2
    print(f'v1 + v2 = {v3}')
    
    v4 = v1 - v2
    print(f'v1 - v2 = {v4}')
    
    v5 = v1 * v2
    print(f'v1 * v2 = {v5}')
    
    v6 = v1.cross(v2)
    print(f'v1 x v2 = {v6}')
    
    # Additional demonstrations
    scalar = 2.5
    v7 = v1 * scalar
    print(f'v1 * {scalar} = {v7}')
    
    v8 = scalar * v1  # Right multiplication
    print(f'{scalar} * v1 = {v8}')
    
    print(f'|v1| = {v1.norm:.4f}')
    print(f'|v2| = {v2.norm:.4f}')
    print(f'v1 < v2: {v1 < v2}')


if __name__ == '__main__':
    main()