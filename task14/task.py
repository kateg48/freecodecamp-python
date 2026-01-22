"""
Module for projectile motion simulation and visualization.

This module provides classes for modeling projectile motion in physics,
calculating trajectories, and creating visual representations of the path.
"""

import math
from typing import NamedTuple


# Constants
GRAVITATIONAL_ACCELERATION: float = 9.81  # m/s²
PROJECTILE_SYMBOL: str = "∙"
X_AXIS_TICK: str = "T"
Y_AXIS_TICK: str = "⊣"


class Coordinate(NamedTuple):
    """Represents a 2D coordinate point."""
    x: float
    y: float


class Projectile:
    """
    Represents a projectile in motion with initial conditions.
    
    This class models projectile motion using physics equations to calculate
    trajectory, displacement, and coordinates at different time points.
    
    Attributes:
        speed: Initial speed in m/s
        height: Initial height in meters
        angle: Launch angle in degrees (0-90)
    
    Examples:
        >>> projectile = Projectile(speed=14, height=7, angle=5)
        >>> print(projectile)
        Projectile details:
        speed: 14 m/s
        height: 7 m
        angle: 5°
        displacement: 10.5 m
    """
    
    __slots__ = ('__speed', '__height', '__angle')
    
    def __init__(self, speed: float, height: float, angle: float) -> None:
        """
        Initialize a projectile with initial conditions.
        
        Args:
            speed: Initial speed in m/s (must be positive)
            height: Initial height in meters (must be non-negative)
            angle: Launch angle in degrees (typically 0-90)
            
        Raises:
            ValueError: If speed or height are invalid
        """
        if speed <= 0:
            raise ValueError("Speed must be positive")
        if height < 0:
            raise ValueError("Height must be non-negative")
        
        self.__speed = float(speed)
        self.__height = float(height)
        self.__angle = math.radians(float(angle))
    
    @property
    def speed(self) -> float:
        """Get the initial speed in m/s."""
        return self.__speed
    
    @speed.setter
    def speed(self, value: float) -> None:
        """
        Set the initial speed.
        
        Args:
            value: New speed in m/s (must be positive)
            
        Raises:
            ValueError: If speed is not positive
        """
        if value <= 0:
            raise ValueError("Speed must be positive")
        self.__speed = float(value)
    
    @property
    def height(self) -> float:
        """Get the initial height in meters."""
        return self.__height
    
    @height.setter
    def height(self, value: float) -> None:
        """
        Set the initial height.
        
        Args:
            value: New height in meters (must be non-negative)
            
        Raises:
            ValueError: If height is negative
        """
        if value < 0:
            raise ValueError("Height must be non-negative")
        self.__height = float(value)
    
    @property
    def angle(self) -> float:
        """Get the launch angle in degrees."""
        return round(math.degrees(self.__angle))
    
    @angle.setter
    def angle(self, value: float) -> None:
        """
        Set the launch angle.
        
        Args:
            value: New angle in degrees
        """
        self.__angle = math.radians(float(value))
    
    def __calculate_displacement(self) -> float:
        """
        Calculate the horizontal displacement (range) of the projectile.
        
        Uses the physics formula for projectile motion with initial height:
        R = (v₀² sin(2θ) + v₀ cos(θ) * sqrt(v₀² sin²(θ) + 2gh)) / g
        
        Returns:
            Horizontal displacement in meters
        """
        horizontal_component = self.__speed * math.cos(self.__angle)
        vertical_component = self.__speed * math.sin(self.__angle)
        squared_component = vertical_component ** 2
        gh_component = 2 * GRAVITATIONAL_ACCELERATION * self.__height
        sqrt_component = math.sqrt(squared_component + gh_component)
        
        return horizontal_component * (vertical_component + sqrt_component) / GRAVITATIONAL_ACCELERATION
    
    def __calculate_y_coordinate(self, x: float) -> float:
        """
        Calculate the y-coordinate for a given x-coordinate.
        
        Uses the trajectory equation:
        y = h + x tan(θ) - (gx²) / (2v₀² cos²(θ))
        
        Args:
            x: Horizontal coordinate
            
        Returns:
            Vertical coordinate (height) at position x
        """
        height_component = self.__height
        angle_component = math.tan(self.__angle) * x
        speed_squared = self.__speed ** 2
        cos_angle_squared = math.cos(self.__angle) ** 2
        acceleration_component = (
            GRAVITATIONAL_ACCELERATION * x ** 2 / (2 * speed_squared * cos_angle_squared)
        )
        
        return height_component + angle_component - acceleration_component
    
    def calculate_all_coordinates(self) -> list[Coordinate]:
        """
        Calculate all coordinates along the projectile trajectory.
        
        Returns:
            List of (x, y) coordinate tuples for each integer x value
            from 0 to the displacement
        """
        displacement = self.__calculate_displacement()
        max_x = math.ceil(displacement)
        
        return [
            Coordinate(x, self.__calculate_y_coordinate(float(x)))
            for x in range(max_x + 1)
        ]
    
    def __str__(self) -> str:
        """
        Return a formatted string representation of the projectile.
        
        Returns:
            Multi-line string with projectile details
        """
        displacement = round(self.__calculate_displacement(), 1)
        return f'''
Projectile details:
speed: {self.speed} m/s
height: {self.height} m
angle: {self.angle}°
displacement: {displacement} m
'''
    
    def __repr__(self) -> str:
        """
        Return a developer-friendly string representation.
        
        Returns:
            String representation suitable for debugging
        """
        return f'{self.__class__.__name__}({self.speed}, {self.height}, {self.angle})'


class Graph:
    """
    Represents a graph for visualizing projectile trajectory.
    
    This class provides methods to create text-based visualizations
    of coordinate data, including tables and ASCII art graphs.
    
    Attributes:
        coordinates: List of coordinate points to visualize
    """
    
    __slots__ = ('__coordinates',)
    
    def __init__(self, coordinates: list[Coordinate]) -> None:
        """
        Initialize a graph with coordinate data.
        
        Args:
            coordinates: List of (x, y) coordinate tuples
        """
        if not coordinates:
            raise ValueError("Coordinates list cannot be empty")
        
        self.__coordinates: list[Coordinate] = coordinates
    
    @property
    def coordinates(self) -> list[Coordinate]:
        """Get the list of coordinates."""
        return self.__coordinates.copy()
    
    def create_coordinates_table(self) -> str:
        """
        Create a formatted table of coordinates.
        
        Returns:
            Multi-line string with a table header and coordinate rows
        """
        table_lines = ['\n  x      y\n']
        
        for coord in self.__coordinates:
            table_lines.append(f'{coord.x:>3}{coord.y:>7.2f}\n')
        
        return ''.join(table_lines)
    
    def create_trajectory(self) -> str:
        """
        Create an ASCII art visualization of the trajectory.
        
        The graph is displayed with the projectile path marked,
        including axis markers for reference.
        
        Returns:
            Multi-line string representing the trajectory graph
        """
        # Round coordinates for display
        rounded_coords = [
            (round(coord.x), round(coord.y))
            for coord in self.__coordinates
        ]
        
        if not rounded_coords:
            return "\n(No coordinates to display)\n"
        
        # Find dimensions
        x_max = max(coord[0] for coord in rounded_coords)
        y_max = max(coord[1] for coord in rounded_coords)
        
        # Initialize matrix with spaces
        matrix = [
            [" " for _ in range(x_max + 1)]
            for _ in range(y_max + 1)
        ]
        
        # Mark projectile positions
        for x, y in rounded_coords:
            if 0 <= y <= y_max and 0 <= x <= x_max:
                # Invert y-axis (matrix origin is top-left, graph origin is bottom-left)
                matrix[y_max - y][x] = PROJECTILE_SYMBOL
        
        # Convert matrix rows to strings
        matrix_lines = ["".join(row) for row in matrix]
        
        # Add y-axis tick marks
        matrix_with_axes = [Y_AXIS_TICK + row for row in matrix_lines]
        
        # Add x-axis tick marks
        x_axis_line = " " + X_AXIS_TICK * (x_max + 1)
        matrix_with_axes.append(x_axis_line)
        
        return "\n" + "\n".join(matrix_with_axes) + "\n"
    
    def __repr__(self) -> str:
        """
        Return a developer-friendly string representation.
        
        Returns:
            String representation suitable for debugging
        """
        return f"Graph({len(self.__coordinates)} coordinates)"


def projectile_helper(speed: float, height: float, angle: float) -> None:
    """
    Helper function to create and display projectile trajectory.
    
    This function creates a projectile, calculates its trajectory,
    and displays the results in both tabular and graphical formats.
    
    Args:
        speed: Initial speed in m/s
        height: Initial height in meters
        angle: Launch angle in degrees
    """
    projectile = Projectile(speed, height, angle)
    print(projectile)
    
    coordinates = projectile.calculate_all_coordinates()
    graph = Graph(coordinates)
    
    table = graph.create_coordinates_table()
    print(table)
    
    trajectory = graph.create_trajectory()
    print(trajectory)


def main() -> None:
    """Main function to demonstrate projectile motion simulation."""
    print("=" * 60)
    print("Projectile Motion Simulation")
    print("=" * 60)
    
    # Example 1: Default parameters
    projectile_helper(14, 7, 5)
    
    print("\n" + "=" * 60)
    print("Additional Examples")
    print("=" * 60)
    
    # Example 2: Different angle
    print("\nExample 2: Higher angle")
    projectile_helper(10, 5, 45)
    
    # Example 3: Different speed
    print("\nExample 3: Higher speed")
    projectile_helper(20, 3, 30)


if __name__ == '__main__':
    main()