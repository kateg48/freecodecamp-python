# Polygon Area Calculator Implementation

## Technical Specification

Build a Polygon Area Calculator Project

In this project you will use object oriented programming to create a Rectangle class and a Square class. The Square class should be a subclass of Rectangle, and inherit its methods and attributes.

### Rectangle class

When a Rectangle object is created, it should be initialized with width and height attributes. The class should also contain the following methods:

- **set_width**
- **set_height**
- **get_area**: Returns area (width * height)
- **get_perimeter**: Returns perimeter (2 * width + 2 * height)
- **get_diagonal**: Returns diagonal ((width ** 2 + height ** 2) ** .5)
- **get_picture**: Returns a string that represents the shape using lines of '*'. The number of lines should be equal to the height and the number of '*' in each line should be equal to the width. There should be a new line (\n) at the end of each line. If the width or height is larger than 50, this should return the string: 'Too big for picture.'.
- **get_amount_inside**: Takes another shape (square or rectangle) as an argument. Returns the number of times the passed in shape could fit inside the shape (with no rotations). For instance, a rectangle with a width of 4 and a height of 8 could fit in two squares with sides of 4.

Additionally, if an instance of a Rectangle is represented as a string, it should look like: `'Rectangle(width=5, height=10)'`.

### Square class

The Square class should be a subclass of Rectangle. When a Square object is created, a single side length is passed in. The `__init__` method should store the side length in both the width and height attributes from the Rectangle class.

The Square class should be able to access the Rectangle class methods but should also contain a `set_side` method. If an instance of a Square is represented as a string, it should look like: `'Square(side=9)'`.

Additionally, the `set_width` and `set_height` methods on the Square class should set both the width and height.

### Usage example

**Example Code:**

```python
rect = Rectangle(10, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))
```

That code should return:

**Example Output:**

```
50
26
Rectangle(width=10, height=3)
**********
**********
**********

81
5.656854249492381
Square(side=4)
****
****
****
****

8
```

## Task Description

The task is to implement a polygon area calculator using Object-Oriented Programming with inheritance. The implementation creates a `Rectangle` class with geometric calculations and visualization, and a `Square` class that inherits from `Rectangle` while maintaining square properties (equal width and height).

### Requirements:
- Implement `Rectangle` class with:
  - Private attributes for width and height (using name mangling)
  - Properties for accessing width and height
  - Setter methods (`set_width`, `set_height`)
  - Geometric calculation methods:
    - `get_area()`: Calculate area
    - `get_perimeter()`: Calculate perimeter
    - `get_diagonal()`: Calculate diagonal length
  - Visualization method: `get_picture()`: ASCII art representation
  - Spatial method: `get_amount_inside()`: Calculate how many shapes fit inside
  - String representation: `__repr__()` method
- Implement `Square` class that inherits from `Rectangle`:
  - Initialize with single side length
  - Override `set_width` and `set_height` to maintain square properties
  - Add `set_side()` method for convenience
  - Custom string representation
- Use encapsulation:
  - Private attributes with name mangling (`__width`, `__height`)
  - Properties for controlled access
  - `__slots__` for memory optimization

### Example Usage:
- **Create Rectangle**: `rect = Rectangle(10, 5)`
- **Calculate area**: `rect.get_area()` → `50`
- **Modify dimensions**: `rect.set_height(3)`
- **Visualize**: `rect.get_picture()` → ASCII art
- **Create Square**: `sq = Square(9)`
- **Square operations**: `sq.set_side(4)`, `sq.get_diagonal()`
- **Fit calculation**: `rect.get_amount_inside(sq)` → number of squares that fit

## Implementation Description

The implementation uses Object-Oriented Programming with inheritance, encapsulation, and geometric calculations:

### 1. **Rectangle Class Structure**

   ```python
   class Rectangle:
       __slots__ = ("__width", "__height")
       
       def __init__(self, width, height):
           self.__width = width
           self.__height = height
   ```
   - **Purpose**: Represents a rectangle with width and height
   - **`__slots__`**: Memory optimization, restricts instance attributes
   - **Name mangling**: `__width` and `__height` are private attributes
   - **Encapsulation**: Attributes cannot be accessed directly from outside

### 2. **Properties for Width and Height**

   ```python
   @property
   def width(self):
       return self.__width
   
   @property
   def height(self):
       return self.__height
   ```
   - **Purpose**: Provide read-only access to private attributes
   - **`@property` decorator**: Makes methods callable as attributes
   - **Usage**: `rect.width` (not `rect.__width`)
   - **Benefits**: Controlled access, can add validation later

### 3. **Setter Methods**

   ```python
   def set_width(self, width):
       self.__width = width
   
   def set_height(self, height):
       self.__height = height
   ```
   - **Purpose**: Modify rectangle dimensions
   - **Direct assignment**: Sets private attributes directly
   - **Usage**: `rect.set_width(10)`

### 4. **Get Area Method**

   ```python
   def get_area(self):
       return self.height * self.width
   ```
   - **Purpose**: Calculates rectangle area
   - **Formula**: Area = width × height
   - **Returns**: Area as float or int
   - **Example**: Rectangle(10, 5) → 50

### 5. **Get Perimeter Method**

   ```python
   def get_perimeter(self):
       return 2 * self.width + 2 * self.height
   ```
   - **Purpose**: Calculates rectangle perimeter
   - **Formula**: Perimeter = 2 × width + 2 × height
   - **Returns**: Perimeter as float or int
   - **Example**: Rectangle(10, 3) → 26

### 6. **Get Diagonal Method**

   ```python
   def get_diagonal(self):
       return (self.width ** 2 + self.height ** 2) ** 0.5
   ```
   - **Purpose**: Calculates diagonal length using Pythagorean theorem
   - **Formula**: Diagonal = √(width² + height²)
   - **Returns**: Diagonal length as float
   - **Example**: Square(4) → √(4² + 4²) = √32 ≈ 5.657

### 7. **Get Picture Method**

   ```python
   def get_picture(self):
       picture = ''
       if self.height > 50 or self.width > 50:
           return "Too big for picture."
       else:
           for i in range(self.height):
               picture += "*" * self.width + "\n"
       return picture
   ```
   - **Purpose**: Creates ASCII art representation of the rectangle
   - **Validation**: Returns error message if dimensions exceed 50
   - **Logic**:
     - Creates `height` number of lines
     - Each line contains `width` number of `*` characters
     - Adds newline after each line
   - **Example**: Rectangle(4, 3) →
     ```
     ****
     ****
     ****
     ```
   - **Edge case**: Large shapes return `"Too big for picture."`

### 8. **Get Amount Inside Method**

   ```python
   def get_amount_inside(self, shape):
       return (self.width // shape.width) * (self.height // shape.height)
   ```
   - **Purpose**: Calculates how many of the given shape can fit inside
   - **Formula**: 
     - Horizontal fit: `width // shape.width` (integer division)
     - Vertical fit: `height // shape.height` (integer division)
     - Total: horizontal × vertical
   - **Logic**: Uses integer division to find how many shapes fit without rotation
   - **Example**: 
     - Rectangle(16, 8) with Square(4) inside
     - Horizontal: 16 // 4 = 4
     - Vertical: 8 // 4 = 2
     - Total: 4 × 2 = 8 squares
   - **Note**: Does not account for rotations or optimal packing

### 9. **String Representation (`__repr__`)**

   ```python
   def __repr__(self):
       return f'Rectangle(width={self.__width}, height={self.__height})'
   ```
   - **Purpose**: Developer-friendly string representation
   - **Format**: `'Rectangle(width=10, height=5)'`
   - **Used by**: `print()`, `repr()`, REPL
   - **Benefits**: Can recreate object from representation

### 10. **Square Class (Inheritance)**

   ```python
   class Square(Rectangle):
       def __init__(self, side):
           self.__height = side
           self.__width = side
   ```
   - **Purpose**: Represents a square (special case of rectangle)
   - **Inheritance**: Inherits all Rectangle methods
   - **Initialization**: Takes single `side` parameter
   - **Square property**: Sets both width and height to same value
   - **Note**: Directly sets private attributes (bypasses parent `__init__`)

### 11. **Square Side Property**

   ```python
   @property
   def side(self):
       return self.__width
   ```
   - **Purpose**: Provides access to square side length
   - **Returns**: Side length (same as width or height)
   - **Usage**: `sq.side` instead of `sq.width` or `sq.height`

### 12. **Square Set Side Method**

   ```python
   def set_side(self, side):
       self.__height = side
       self.__width = side
   ```
   - **Purpose**: Sets square side length (maintains square property)
   - **Logic**: Sets both width and height to same value
   - **Usage**: `sq.set_side(5)`
   - **Convenience**: Square-specific method for setting dimensions

### 13. **Square Overridden Setters**

   ```python
   def set_height(self, side):
       self.__height = side
       self.__width = side
   
   def set_width(self, side):
       self.__height = side
       self.__width = side
   ```
   - **Purpose**: Override parent setters to maintain square property
   - **Logic**: When width or height is set, both are set to same value
   - **Benefits**: Square always remains square, even when using Rectangle methods
   - **Example**: `sq.set_width(5)` → both width and height become 5

### 14. **Square Properties (Overridden)**

   ```python
   @property
   def height(self):
       return self.__height
   
   @property
   def width(self):
       return self.__width
   ```
   - **Purpose**: Override parent properties (if needed for consistency)
   - **Returns**: Same as parent (access to private attributes)
   - **Note**: May be redundant but ensures consistency

### 15. **Square String Representation**

   ```python
   def __repr__(self):
       return f'Square(side={self.__width})'
   ```
   - **Purpose**: Square-specific string representation
   - **Format**: `'Square(side=9)'` instead of `'Rectangle(width=9, height=9)'`
   - **Benefits**: More intuitive for squares

### 16. **Key Features**

   - **Inheritance**:
     - Square inherits all Rectangle methods
     - Code reuse: no duplication of calculation methods
     - Polymorphism: Square can be used where Rectangle is expected
   
   - **Encapsulation**:
     - Private attributes with name mangling
     - Properties for controlled access
     - `__slots__` for memory optimization
   
   - **Square Property Maintenance**:
     - Overridden setters ensure width == height
     - Square-specific `set_side()` method
     - Square remains square even when using Rectangle methods
   
   - **Geometric Calculations**:
     - Area, perimeter, diagonal calculations
     - Spatial calculations (fitting shapes inside)
     - ASCII art visualization

### 17. **Mathematical Concepts**

   **Area**:
   - Rectangle: A = width × height
   - Square: A = side²
   
   **Perimeter**:
   - Rectangle: P = 2(width + height)
   - Square: P = 4 × side
   
   **Diagonal**:
   - Rectangle: d = √(width² + height²)
   - Square: d = side × √2
   
   **Fitting Shapes**:
   - Uses integer division to find how many shapes fit
   - Horizontal: `container_width // shape_width`
   - Vertical: `container_height // shape_height`
   - Total: horizontal × vertical

### 18. **Example Walkthrough**

   ```python
   rect = Rectangle(10, 5)
   print(rect.get_area())        # 10 * 5 = 50
   
   rect.set_height(3)
   print(rect.get_perimeter())   # 2*10 + 2*3 = 26
   print(rect)                   # Rectangle(width=10, height=3)
   print(rect.get_picture())     # ASCII art: 3 lines of 10 asterisks
   
   sq = Square(9)
   print(sq.get_area())          # 9 * 9 = 81
   
   sq.set_side(4)
   print(sq.get_diagonal())      # √(4² + 4²) = √32 ≈ 5.657
   print(sq)                     # Square(side=4)
   print(sq.get_picture())       # ASCII art: 4x4 square
   
   rect.set_height(8)
   rect.set_width(16)
   print(rect.get_amount_inside(sq))  # (16//4) * (8//4) = 4 * 2 = 8
   ```

### 19. **Edge Cases Handled**

   - **Large shapes**: `get_picture()` returns error message for dimensions > 50
   - **Square property**: Square always maintains width == height
   - **Integer division**: `get_amount_inside()` uses `//` for whole shapes only
   - **Zero dimensions**: Not explicitly handled (would result in empty picture)
   - **Negative dimensions**: Not validated (would cause issues)

### 20. **Python Features Demonstrated**

   - **Classes and Objects**: Rectangle and Square classes
   - **Inheritance**: Square extends Rectangle
   - **Encapsulation**: Private attributes with name mangling
   - **Properties**: `@property` decorator for getters
   - **Method Overriding**: Square overrides setters and `__repr__`
   - **`__slots__`**: Memory optimization
   - **String Formatting**: F-strings in `__repr__`
   - **Mathematical Operations**: Area, perimeter, diagonal calculations
   - **String Concatenation**: Building ASCII art picture

### 21. **Design Patterns**

   - **Inheritance**: Square is-a Rectangle
   - **Encapsulation**: Private attributes with public interface
   - **Polymorphism**: Square can be used as Rectangle
   - **Method Overriding**: Customizing behavior in subclass

This implementation demonstrates the use of:
- **Classes and Objects**: Rectangle and Square classes
- **Inheritance**: Square inherits from Rectangle
- **Encapsulation**: Private attributes and properties
- **Method Overriding**: Customizing parent class methods
- **Geometric Calculations**: Area, perimeter, diagonal formulas
- **ASCII Art**: String-based visualization
- **Spatial Calculations**: Fitting shapes inside other shapes
- **String Representation**: Custom `__repr__` methods
- **Memory Optimization**: `__slots__` usage

