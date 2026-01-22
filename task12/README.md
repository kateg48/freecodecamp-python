# Vector Space Implementation with Special Methods

## Technical Specification

In this project, you are going to explore some of the most common special methods while learning about vectors by building a vector space.

## Task Description

The task is to implement a vector space by creating vector classes for 2D (R²) and 3D (R³) vectors. The implementation demonstrates Python's special methods (also known as magic methods or dunder methods) to enable intuitive mathematical operations on vector objects. The project uses inheritance to extend 2D vector functionality to 3D vectors.

### Requirements:
- Implement `R2Vector` class for 2D vectors with:
  - Initialization with x and y components (keyword-only arguments)
  - Vector norm (magnitude) calculation
  - String representation (`__str__` and `__repr__`)
  - Arithmetic operations: addition (`__add__`), subtraction (`__sub__`), multiplication (`__mul__`)
  - Comparison operations: equality (`__eq__`, `__ne__`), ordering (`__lt__`, `__gt__`, `__le__`, `__ge__`)
- Implement `R3Vector` class that inherits from `R2Vector`:
  - Extends to 3D with z component
  - Inherits all 2D vector operations
  - Adds cross product operation for 3D vectors
- Support multiple multiplication modes:
  - Scalar multiplication: `vector * number`
  - Dot product: `vector1 * vector2`
- Use special methods to enable Python operators (`+`, `-`, `*`, `==`, `<`, etc.)
- Handle type checking and return `NotImplemented` for invalid operations

### Example Usage:
- **2D Vector Creation**: `v1 = R2Vector(x=2, y=3)`
- **3D Vector Creation**: `v1 = R3Vector(x=2, y=3, z=1)`
- **Vector Addition**: `v3 = v1 + v2` → Component-wise addition
- **Vector Subtraction**: `v4 = v1 - v2` → Component-wise subtraction
- **Scalar Multiplication**: `v5 = v1 * 2` → Each component multiplied by scalar
- **Dot Product**: `result = v1 * v2` → Returns scalar value
- **Cross Product** (3D only): `v6 = v1.cross(v2)` → Returns new 3D vector
- **Comparison**: `v1 < v2` → Compares vector magnitudes (norms)

## Implementation Description

The implementation uses Object-Oriented Programming with inheritance and Python's special methods to create an intuitive vector space:

### 1. **R2Vector Class Structure**

   ```python
   class R2Vector:
       def __init__(self, *, x, y):
           self.x = x
           self.y = y
   ```
   - **Purpose**: Represents a 2D vector in R² space
   - **Keyword-only arguments**: `*` forces x and y to be passed as keywords
   - **Benefits**: Prevents positional argument errors, makes code more readable
   - **Attributes**: `x` and `y` components of the vector

### 2. **Vector Norm Calculation**

   ```python
   def norm(self):
       return sum(val**2 for val in vars(self).values())**0.5
   ```
   - **Purpose**: Calculates the Euclidean norm (magnitude/length) of the vector
   - **Formula**: √(x² + y²) for 2D, √(x² + y² + z²) for 3D
   - **`vars(self)`**: Returns dictionary of instance variables
   - **Generator expression**: `val**2 for val in vars(self).values()` squares each component
   - **`sum()`**: Adds all squared components
   - **`**0.5`**: Takes square root
   - **Benefits**: Works for both 2D and 3D vectors automatically (inheritance)

### 3. **String Representation Methods**

   **`__str__` Method**:
   ```python
   def __str__(self):
       return str(tuple(getattr(self, i) for i in vars(self)))
   ```
   - **Purpose**: User-friendly string representation
   - **Output**: Tuple format like `(2, 3)` for 2D or `(2, 3, 1)` for 3D
   - **`getattr(self, i)`**: Dynamically gets attribute value by name
   - **`vars(self)`**: Gets all instance variable names
   - **Used by**: `print()`, `str()`, f-strings

   **`__repr__` Method**:
   ```python
   def __repr__(self):
       arg_list = [f'{key}={val}' for key, val in vars(self).items()]
       args = ', '.join(arg_list)
       return f'{self.__class__.__name__}({args})'
   ```
   - **Purpose**: Developer-friendly representation (should be valid Python code)
   - **Output**: `R2Vector(x=2, y=3)` or `R3Vector(x=2, y=3, z=1)`
   - **List comprehension**: Creates formatted key=value pairs
   - **`self.__class__.__name__`**: Gets the class name dynamically
   - **Used by**: REPL, `repr()`, debugging
   - **Benefits**: Can recreate object by copying the representation

### 4. **Addition Special Method (`__add__`)**

   ```python
   def __add__(self, other):
       if type(self) != type(other):
           return NotImplemented
       kwargs = {i: getattr(self, i) + getattr(other, i) for i in vars(self)}
       return self.__class__(**kwargs)
   ```
   - **Purpose**: Enables `+` operator: `v1 + v2`
   - **Type checking**: Ensures both operands are the same type
   - **`NotImplemented`**: Signals Python to try `other.__radd__()` or raise TypeError
   - **Dictionary comprehension**: Adds corresponding components
   - **`self.__class__`**: Returns the actual class (works with inheritance)
   - **`**kwargs`**: Unpacks dictionary as keyword arguments
   - **Returns**: New vector of the same type with added components
   - **Example**: `R2Vector(x=1, y=2) + R2Vector(x=3, y=4)` → `R2Vector(x=4, y=6)`

### 5. **Subtraction Special Method (`__sub__`)**

   ```python
   def __sub__(self, other):
       if type(self) != type(other):
           return NotImplemented
       kwargs = {i: getattr(self, i) - getattr(other, i) for i in vars(self)}
       return self.__class__(**kwargs)
   ```
   - **Purpose**: Enables `-` operator: `v1 - v2`
   - **Similar to addition**: Subtracts corresponding components
   - **Returns**: New vector with subtracted components
   - **Example**: `R2Vector(x=5, y=3) - R2Vector(x=2, y=1)` → `R2Vector(x=3, y=2)`

### 6. **Multiplication Special Method (`__mul__`)**

   ```python
   def __mul__(self, other):
       if type(other) in (int, float):
           kwargs = {i: getattr(self, i) * other for i in vars(self)}
           return self.__class__(**kwargs)        
       elif type(self) == type(other):
           args = [getattr(self, i) * getattr(other, i) for i in vars(self)]
           return sum(args)            
       return NotImplemented
   ```
   - **Purpose**: Enables `*` operator with two behaviors:
     - **Scalar multiplication**: `vector * number` → Each component multiplied
     - **Dot product**: `vector1 * vector2` → Returns scalar value
   - **Scalar multiplication**:
     - Checks if `other` is `int` or `float`
     - Multiplies each component by the scalar
     - Returns new vector
     - **Example**: `R2Vector(x=2, y=3) * 2` → `R2Vector(x=4, y=6)`
   - **Dot product**:
     - Checks if both operands are same vector type
     - Multiplies corresponding components: `x1*x2 + y1*y2` (or + z1*z2 for 3D)
     - Returns scalar (sum of products)
     - **Example**: `R2Vector(x=2, y=3) * R2Vector(x=1, y=4)` → `2*1 + 3*4 = 14`
   - **`NotImplemented`**: Returned for unsupported types

### 7. **Equality Special Methods (`__eq__`, `__ne__`)**

   ```python
   def __eq__(self, other):
       if type(self) != type(other):
           return NotImplemented
       return all(getattr(self, i) == getattr(other, i) for i in vars(self))
       
   def __ne__(self, other):
       return not self == other
   ```
   - **Purpose**: Enables `==` and `!=` operators
   - **`__eq__`**: 
     - Type checking ensures same vector type
     - **`all()`**: Returns True only if all components are equal
     - **Generator expression**: Compares each component
     - **Example**: `R2Vector(x=2, y=3) == R2Vector(x=2, y=3)` → `True`
   - **`__ne__`**: 
     - Delegates to `__eq__` and negates result
     - Python default would work, but explicit is clearer

### 8. **Comparison Special Methods (`__lt__`, `__gt__`, `__le__`, `__ge__`)**

   ```python
   def __lt__(self, other):
       if type(self) != type(other):
           return NotImplemented
       return self.norm() < other.norm()
   
   def __gt__(self, other):
       if type(self) != type(other):
           return NotImplemented
       return self.norm() > other.norm()
   
   def __le__(self, other):
       return not self > other
   
   def __ge__(self, other):
       return not self < other
   ```
   - **Purpose**: Enables comparison operators (`<`, `>`, `<=`, `>=`)
   - **Comparison basis**: Uses vector norms (magnitudes), not component-wise
   - **`__lt__`**: Less than - compares norms
   - **`__gt__`**: Greater than - compares norms
   - **`__le__`**: Less than or equal - uses `not >`
   - **`__ge__`**: Greater than or equal - uses `not <`
   - **Example**: `R2Vector(x=1, y=1) < R2Vector(x=3, y=4)` → `True` (√2 < 5)
   - **Benefits**: Allows sorting vectors by magnitude

### 9. **R3Vector Class (Inheritance)**

   ```python
   class R3Vector(R2Vector):
       def __init__(self, *, x, y, z):
           super().__init__(x=x, y=y)
           self.z = z
   ```
   - **Purpose**: Extends R2Vector to 3D space
   - **Inheritance**: Inherits all R2Vector methods and special methods
   - **`super().__init__()`**: Calls parent class constructor for x and y
   - **Additional attribute**: `z` component for 3D
   - **Benefits**: 
     - Code reuse (all 2D operations work for 3D)
     - `norm()` automatically works (uses `vars(self)` which includes z)
     - All special methods work for 3D vectors

### 10. **Cross Product Method (3D Only)**

   ```python
   def cross(self, other):
       if type(self) != type(other):
           return NotImplemented
       kwargs = {
           'x': self.y * other.z - self.z * other.y,
           'y': self.z * other.x - self.x * other.z,
           'z': self.x * other.y - self.y * other.x
       }
       return self.__class__(**kwargs)
   ```
   - **Purpose**: Calculates cross product of two 3D vectors
   - **Mathematical formula**: 
     - `x = y1*z2 - z1*y2`
     - `y = z1*x2 - x1*z2`
     - `z = x1*y2 - y1*x2`
   - **Type checking**: Ensures both are R3Vector
   - **Returns**: New R3Vector perpendicular to both input vectors
   - **Properties**: 
     - Result is orthogonal to both input vectors
     - Magnitude equals area of parallelogram formed by inputs
     - `v1 × v2 = -(v2 × v1)` (anti-commutative)
   - **Example**: `R3Vector(x=1, y=0, z=0).cross(R3Vector(x=0, y=1, z=0))` → `R3Vector(x=0, y=0, z=1)`

### 11. **Key Features**

   - **Special Methods (Magic Methods)**:
     - Enable intuitive operator syntax (`+`, `-`, `*`, `==`, `<`, etc.)
     - Make objects behave like built-in types
     - Follow Python conventions for operator overloading
   
   - **Inheritance**:
     - R3Vector inherits all R2Vector functionality
     - Extends functionality without code duplication
     - Demonstrates OOP principles
   
   - **Dynamic Attribute Access**:
     - Uses `vars(self)` and `getattr()` for flexibility
     - Works automatically with inherited classes
     - Makes code more maintainable
   
   - **Type Safety**:
     - Type checking prevents invalid operations
     - Returns `NotImplemented` for unsupported types
     - Follows Python's operator overloading protocol
   
   - **Mathematical Operations**:
     - Vector addition and subtraction
     - Scalar multiplication
     - Dot product (inner product)
     - Cross product (3D only)
     - Vector norm (magnitude)
     - Comparison by magnitude

### 12. **Special Methods Overview**

   | Special Method | Operator | Purpose |
   |---------------|----------|---------|
   | `__init__` | Constructor | Initialize vector with components |
   | `__str__` | `str()`, `print()` | User-friendly string representation |
   | `__repr__` | `repr()` | Developer-friendly representation |
   | `__add__` | `+` | Vector addition |
   | `__sub__` | `-` | Vector subtraction |
   | `__mul__` | `*` | Scalar multiplication or dot product |
   | `__eq__` | `==` | Equality comparison |
   | `__ne__` | `!=` | Inequality comparison |
   | `__lt__` | `<` | Less than (by norm) |
   | `__gt__` | `>` | Greater than (by norm) |
   | `__le__` | `<=` | Less than or equal |
   | `__ge__` | `>=` | Greater than or equal |

### 13. **Example Usage and Output**

   ```python
   v1 = R3Vector(x=2, y=3, z=1)
   v2 = R3Vector(x=0.5, y=1.25, z=2)
   
   print(f'v1 = {v1}')           # v1 = (2, 3, 1)
   print(f'v2 = {v2}')           # v2 = (0.5, 1.25, 2)
   
   v3 = v1 + v2                  # Vector addition
   print(f'v1 + v2 = {v3}')     # v1 + v2 = (2.5, 4.25, 3)
   
   v4 = v1 - v2                  # Vector subtraction
   print(f'v1 - v2 = {v4}')     # v1 - v2 = (1.5, 1.75, -1)
   
   v5 = v1 * v2                  # Dot product
   print(f'v1 * v2 = {v5}')     # v1 * v2 = 8.25
   
   v6 = v1.cross(v2)             # Cross product
   print(f'v1 x v2 = {v6}')     # v1 x v2 = (4.75, -3.5, 1.0)
   ```

### 14. **Mathematical Concepts**

   **Vector Addition**:
   - Component-wise addition: `(x1, y1) + (x2, y2) = (x1+x2, y1+y2)`
   - Geometric: Head-to-tail addition
   
   **Vector Subtraction**:
   - Component-wise subtraction: `(x1, y1) - (x2, y2) = (x1-x2, y1-y2)`
   - Geometric: Vector from v2 to v1
   
   **Scalar Multiplication**:
   - Each component multiplied: `k * (x, y) = (kx, ky)`
   - Geometric: Scales vector by factor k
   
   **Dot Product**:
   - `(x1, y1) · (x2, y2) = x1*x2 + y1*y2`
   - Geometric: `|v1| * |v2| * cos(θ)` where θ is angle between vectors
   - Returns scalar value
   
   **Cross Product** (3D):
   - Returns vector perpendicular to both inputs
   - Magnitude: `|v1 × v2| = |v1| * |v2| * sin(θ)`
   - Direction: Right-hand rule
   
   **Vector Norm**:
   - Euclidean norm: `√(x² + y²)` for 2D, `√(x² + y² + z²)` for 3D
   - Represents vector magnitude/length

### 15. **Python Features Demonstrated**

   - **Special Methods**: Operator overloading with dunder methods
   - **Inheritance**: Class hierarchy and method overriding
   - **Keyword-only Arguments**: `*` in function signature
   - **Dynamic Attribute Access**: `getattr()`, `vars()`, `setattr()`
   - **Type Checking**: Runtime type validation
   - **NotImplemented Protocol**: Proper operator overloading
   - **Generator Expressions**: Efficient iteration
   - **List Comprehensions**: Concise data transformation
   - **Dictionary Comprehensions**: Dynamic dictionary creation
   - **F-strings**: String formatting
   - **Class Methods**: `self.__class__` for dynamic class reference
   - **Super()**: Parent class method calls

### 16. **Design Patterns**

   - **Operator Overloading**: Making objects work with Python operators
   - **Inheritance**: Code reuse through class hierarchy
   - **Polymorphism**: Same interface for 2D and 3D vectors
   - **Encapsulation**: Data and methods bundled in classes
   - **NotImplemented Pattern**: Proper handling of unsupported operations

### 17. **Edge Cases Handled**

   - **Type Mismatch**: Returns `NotImplemented` for different types
   - **Invalid Operations**: Type checking prevents errors
   - **Empty Operations**: All operations work with zero vectors
   - **Negative Components**: Handled correctly in all operations
   - **Float Precision**: Works with floating-point numbers
   - **Inheritance Compatibility**: All methods work for both 2D and 3D

This implementation demonstrates the use of:
- **Classes and Objects**: Vector classes with instance attributes
- **Inheritance**: R3Vector extends R2Vector
- **Special Methods**: Operator overloading with dunder methods
- **Dynamic Attribute Access**: Using `vars()` and `getattr()`
- **Type Safety**: Runtime type checking
- **Mathematical Operations**: Vector space operations
- **Polymorphism**: Same interface for different vector dimensions
- **Code Reuse**: Inheritance eliminates duplication
- **Python Protocols**: Following operator overloading conventions
- **Mathematical Concepts**: Vector algebra and linear algebra operations

