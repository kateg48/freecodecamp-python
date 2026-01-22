# Equation Solver with Abstract Base Classes

## Technical Specification

In this project, you'll discover how to implement an interface in Python while building a simple equation solver program.

## Task Description

The task is to implement an equation solver program using Python's Abstract Base Classes (ABC) to create an interface pattern. The implementation demonstrates how to define abstract methods that must be implemented by subclasses, ensuring a consistent interface for different types of equations. The project includes linear and quadratic equation solvers that inherit from a common abstract base class.

### Requirements:
- Implement an abstract `Equation` base class using ABC:
  - Define abstract methods `solve()` and `analyze()` that must be implemented by subclasses
  - Validate class attributes (`degree` and `type`) using `__init_subclass__`
  - Validate constructor arguments (count, types, and leading coefficient)
  - Store coefficients in a dictionary with degree as key
  - Provide string representation of equations
- Implement `LinearEquation` class:
  - Degree 1 equation: ax + b = 0
  - Solve for single root: x = -b/a
  - Analyze slope and y-intercept
- Implement `QuadraticEquation` class:
  - Degree 2 equation: ax² + bx + c = 0
  - Calculate discriminant (delta)
  - Solve for roots using quadratic formula
  - Handle cases: no real roots, one root, or two roots
  - Analyze vertex, concavity, and min/max
- Implement `solver()` function:
  - Accepts any Equation object (polymorphism)
  - Formats and displays equation, solutions, and analysis
  - Uses pattern matching for different result types
  - Returns formatted output string

### Example Usage:
- **Linear Equation**: `LinearEquation(2, 3)` → Represents 2x + 3 = 0
- **Quadratic Equation**: `QuadraticEquation(1, 2, 1)` → Represents x² + 2x + 1 = 0
- **Solving**: `solver(equation)` → Returns formatted solution and analysis
- **Output Format**: Displays equation type, equation string, solutions, and details

## Implementation Description

The implementation uses Abstract Base Classes (ABC) to create an interface pattern, ensuring all equation types implement required methods:

### 1. **Abstract Base Class Setup**

   ```python
   from abc import ABC, abstractmethod
   
   class Equation(ABC):
       degree: int
       type: str
   ```
   - **Purpose**: Defines the interface that all equation types must follow
   - **`ABC`**: Abstract Base Class from `abc` module
   - **Class attributes**: `degree` and `type` must be defined by subclasses
   - **Benefits**: Enforces interface contract, prevents instantiation of base class

### 2. **Constructor with Validation (`__init__`)**

   ```python
   def __init__(self, *args):
       if (self.degree + 1) != len(args):
           raise TypeError(...)
       if any(not isinstance(arg, (int, float)) for arg in args):
           raise TypeError("Coefficients must be of type 'int' or 'float'")
       if args[0] == 0:
           raise ValueError("Highest degree coefficient must be different from zero")
       self.coefficients = {(len(args) - n - 1): arg for n, arg in enumerate(args)}
   ```
   - **Purpose**: Validates and stores equation coefficients
   - **Argument count validation**: Ensures correct number of coefficients (degree + 1)
     - Linear: 2 coefficients (a, b)
     - Quadratic: 3 coefficients (a, b, c)
   - **Type validation**: All coefficients must be int or float
   - **Leading coefficient validation**: Highest degree coefficient cannot be zero
   - **Coefficient storage**: Dictionary with degree as key
     - Example: `{1: 2, 0: 3}` for 2x + 3 (degree 1 has coefficient 2, degree 0 has coefficient 3)
   - **Dictionary comprehension**: Maps degree to coefficient value

### 3. **Subclass Validation (`__init_subclass__`)**

   ```python
   def __init_subclass__(cls):
       if not hasattr(cls, "degree"):
           raise AttributeError(...)
       if not hasattr(cls, "type"):
           raise AttributeError(...)
   ```
   - **Purpose**: Validates that subclasses define required class attributes
   - **`__init_subclass__`**: Called when a subclass is created (not when instantiated)
   - **`hasattr()`**: Checks if attribute exists
   - **Benefits**: Catches missing attributes at class definition time, not runtime
   - **Error prevention**: Ensures all equation types have degree and type defined

### 4. **String Representation (`__str__`)**

   ```python
   def __str__(self):
       terms = []
       for n, coefficient in self.coefficients.items():
           if not coefficient:
               continue
           if n == 0:
               terms.append(f'{coefficient:+}')
           elif n == 1:
               terms.append(f'{coefficient:+}x')
           else:
               terms.append(f"{coefficient:+}x**{n}")
       equation_string = ' '.join(terms) + ' = 0'
       return re.sub(r"(?<!\d)1(?=x)", "", equation_string.strip("+"))
   ```
   - **Purpose**: Creates human-readable equation string
   - **Term building**: Iterates through coefficients dictionary
   - **Skip zero coefficients**: Omits terms with zero coefficient
   - **Format by degree**:
     - Degree 0: `+3` or `-2` (constant term)
     - Degree 1: `+2x` or `-5x` (linear term)
     - Degree 2+: `+x**2` or `-3x**3` (higher degree terms)
   - **`:+` format specifier**: Always shows sign (+ or -)
   - **Regex substitution**: Removes coefficient 1 before x (e.g., `+1x` → `+x`)
   - **`strip("+")`**: Removes leading + if first term is positive
   - **Example**: `2x + 3 = 0` or `x**2 + 2x + 1 = 0`

### 5. **Abstract Methods**

   ```python
   @abstractmethod
   def solve(self):
       pass
       
   @abstractmethod
   def analyze(self):
       pass
   ```
   - **Purpose**: Define interface that subclasses must implement
   - **`@abstractmethod`**: Decorator marks methods as abstract
   - **`solve()`**: Must return list of roots (empty list if no real roots)
   - **`analyze()`**: Must return dictionary with equation-specific analysis
   - **Benefits**: 
     - Cannot instantiate `Equation` directly
     - Forces subclasses to implement required methods
     - Enables polymorphism (treat all equations the same way)

### 6. **LinearEquation Class**

   ```python
   class LinearEquation(Equation):
       degree = 1
       type = 'Linear Equation'
   ```
   - **Purpose**: Represents first-degree equations (ax + b = 0)
   - **Class attributes**: Define degree and type
   - **Inheritance**: Inherits from `Equation` abstract class

   **`solve()` Method**:
   ```python
   def solve(self):
       a, b = self.coefficients.values()
       x = -b / a
       return [x]
   ```
   - **Formula**: x = -b/a
   - **Unpacking**: Gets coefficients a and b from dictionary values
   - **Returns**: List with single root
   - **Example**: `LinearEquation(2, 3)` → x = -3/2 = -1.5

   **`analyze()` Method**:
   ```python
   def analyze(self):
       slope, intercept = self.coefficients.values()
       return {'slope': slope, 'intercept': intercept}
   ```
   - **Purpose**: Returns linear equation properties
   - **Slope**: Coefficient of x (a)
   - **Y-intercept**: Constant term (b)
   - **Returns**: Dictionary with slope and intercept
   - **Example**: `LinearEquation(2, 3)` → `{'slope': 2, 'intercept': 3}`

### 7. **QuadraticEquation Class**

   ```python
   class QuadraticEquation(Equation):
       degree = 2
       type = 'Quadratic Equation'
   ```
   - **Purpose**: Represents second-degree equations (ax² + bx + c = 0)
   - **Class attributes**: Define degree and type

   **Constructor Override**:
   ```python
   def __init__(self, *args):
       super().__init__(*args)
       a, b, c = self.coefficients.values()
       self.delta = b**2 - 4 * a * c
   ```
   - **Calls parent**: Uses `super().__init__()` to validate and store coefficients
   - **Discriminant calculation**: Δ = b² - 4ac
   - **Stores delta**: Instance variable for later use in solving
   - **Purpose**: Determines number and type of roots

   **`solve()` Method**:
   ```python
   def solve(self):
       if self.delta < 0:
           return []
       a, b, _ = self.coefficients.values()
       x1 = (-b + (self.delta) ** 0.5) / (2 * a)
       x2 = (-b - (self.delta) ** 0.5) / (2 * a)
       if self.delta == 0:
           return [x1]
       return [x1, x2]
   ```
   - **Quadratic formula**: x = (-b ± √Δ) / (2a)
   - **Delta < 0**: No real roots, returns empty list
   - **Delta = 0**: One real root (repeated), returns single-element list
   - **Delta > 0**: Two real roots, returns two-element list
   - **Unpacking**: Gets a, b, c (c ignored with `_`)

   **`analyze()` Method**:
   ```python
   def analyze(self):
       a, b, c = self.coefficients.values()
       x = -b / (2 * a)
       y = a * x**2 + b * x + c
       if a > 0:
           concavity = 'upwards'
           min_max = 'min'
       else:
           concavity = 'downwards'
           min_max = 'max'
       return {'x': x, 'y': y, 'min_max': min_max, 'concavity': concavity}
   ```
   - **Purpose**: Returns quadratic equation properties
   - **Vertex calculation**: 
     - x-coordinate: -b/(2a)
     - y-coordinate: Plug x into equation
   - **Concavity**: Determined by sign of a
     - a > 0: Opens upward (minimum)
     - a < 0: Opens downward (maximum)
   - **Returns**: Dictionary with vertex coordinates, min/max type, and concavity

### 8. **Solver Function**

   ```python
   def solver(equation):
       if not isinstance(equation, Equation):
           raise TypeError("Argument must be an Equation object")
   ```
   - **Purpose**: Formats and displays equation solutions
   - **Type checking**: Ensures argument is an Equation instance
   - **Polymorphism**: Works with any Equation subclass

   **Header Formatting**:
   ```python
   output_string = f'\n{equation.type:-^24}'
   output_string += f'\n\n{equation!s:^24}\n\n'
   output_string += f'{"Solutions":-^24}\n\n'
   ```
   - **Centered formatting**: `:-^24` centers text with dashes, 24 characters wide
   - **`!s`**: Uses `__str__` method explicitly
   - **Builds output**: Accumulates formatted string

   **Solution Formatting with Pattern Matching**:
   ```python
   results = equation.solve()
   match results:
       case []:
           result_list = ['No real roots']
       case [x]:
           result_list = [f'x = {x:+.3f}']
       case [x1, x2]:
           result_list = [f'x1 = {x1:+.3f}', f'x2 = {x2:+.3f}']
   ```
   - **Pattern matching**: Uses `match` statement (Python 3.10+)
   - **Empty list**: No real roots (quadratic with negative delta)
   - **Single element**: One root (linear or quadratic with delta = 0)
   - **Two elements**: Two roots (quadratic with positive delta)
   - **Format specifier**: `:+.3f` shows sign and 3 decimal places

   **Details Formatting with Pattern Matching**:
   ```python
   details = equation.analyze()
   match details:
       case {'slope': slope, 'intercept': intercept}:
           details_list = [f'slope = {slope:>16.3f}', f'y-intercept = {intercept:>10.3f}']
       case {'x': x, 'y': y, 'min_max': min_max, 'concavity': concavity}:
           coord = f'({x:.3f}, {y:.3f})'
           details_list = [f'concavity = {concavity:>11}', f'{min_max} = {coord:>18}']
   ```
   - **Dictionary pattern matching**: Matches dictionary structure
   - **Linear details**: Slope and y-intercept
   - **Quadratic details**: Concavity and vertex (min/max)
   - **Right alignment**: `:>N` aligns numbers to the right
   - **Returns**: Complete formatted output string

### 9. **Key Features**

   - **Abstract Base Classes (ABC)**:
     - Defines interface contract
     - Prevents instantiation of abstract class
     - Forces implementation of abstract methods
   
   - **Polymorphism**:
     - `solver()` function works with any Equation subclass
     - Same interface for different equation types
     - Enables extensibility (easy to add new equation types)
   
   - **Validation**:
     - Constructor validates argument count and types
     - `__init_subclass__` validates class attributes
     - Type checking in `solver()` function
   
   - **Pattern Matching**:
     - Modern Python feature (3.10+)
     - Clean handling of different result types
     - Dictionary pattern matching for analysis results
   
   - **String Formatting**:
     - Beautiful equation representation
     - Centered output formatting
     - Sign handling and coefficient simplification

### 10. **Mathematical Concepts**

   **Linear Equations**:
   - General form: ax + b = 0
   - Solution: x = -b/a
   - Graph: Straight line
   - Properties: Slope (a) and y-intercept (b)

   **Quadratic Equations**:
   - General form: ax² + bx + c = 0
   - Discriminant: Δ = b² - 4ac
   - Solutions:
     - Δ > 0: Two distinct real roots
     - Δ = 0: One repeated real root
     - Δ < 0: No real roots (complex roots)
   - Quadratic formula: x = (-b ± √Δ) / (2a)
   - Vertex: (-b/(2a), f(-b/(2a)))
   - Concavity: Upward if a > 0, downward if a < 0

### 11. **Python Features Demonstrated**

   - **Abstract Base Classes**: `ABC` and `@abstractmethod` decorator
   - **Inheritance**: Subclasses extending base class
   - **Polymorphism**: Same interface for different types
   - **Pattern Matching**: `match` statement with list and dict patterns
   - **Class Attributes**: `degree` and `type` as class variables
   - **`__init_subclass__`**: Hook for subclass validation
   - **Dictionary Comprehensions**: Building coefficients dictionary
   - **Regular Expressions**: `re.sub()` for string formatting
   - **String Formatting**: F-strings with format specifiers
   - **Type Checking**: `isinstance()` and `hasattr()`
   - **Exception Handling**: Custom error messages
   - **Unpacking**: Tuple and dictionary unpacking
   - **Generator Expressions**: `any()` with generator

### 12. **Design Patterns**

   - **Interface Pattern**: Abstract base class defines contract
   - **Template Method Pattern**: Base class defines structure, subclasses implement details
   - **Polymorphism**: Same interface, different implementations
   - **Validation Pattern**: Multiple validation layers (constructor, subclass hook, type checking)

### 13. **Example Usage and Output**

   ```python
   lin_eq = LinearEquation(2, 3)
   quadr_eq = QuadraticEquation(1, 2, 1)
   print(solver(quadr_eq))
   ```

   **Output for QuadraticEquation(1, 2, 1)**:
   ```
   ---Quadratic Equation---
   
        x**2 + 2x + 1 = 0        
   
   --------Solutions--------
   
          x = -1.000          
   
   ---------Details----------
   
   concavity =   upwards
            min =      (-1.000, 0.000)
   ```

   **Output for LinearEquation(2, 3)**:
   ```
   ----Linear Equation-----
   
           2x + 3 = 0           
   
   --------Solutions--------
   
          x = -1.500          
   
   ---------Details----------
   
   slope =            2.000
   y-intercept =      3.000
   ```

### 14. **Error Handling**

   - **Missing class attributes**: `__init_subclass__` raises AttributeError
   - **Wrong argument count**: Constructor raises TypeError
   - **Invalid coefficient types**: Constructor raises TypeError
   - **Zero leading coefficient**: Constructor raises ValueError
   - **Invalid solver argument**: `solver()` raises TypeError

### 15. **Extensibility**

   The design allows easy addition of new equation types:
   ```python
   class CubicEquation(Equation):
       degree = 3
       type = 'Cubic Equation'
       
       def solve(self):
           # Implementation for cubic equations
           pass
       
       def analyze(self):
           # Implementation for cubic analysis
           pass
   ```
   - Just define `degree`, `type`, and implement abstract methods
   - `solver()` function works automatically (polymorphism)
   - No changes needed to existing code

This implementation demonstrates the use of:
- **Abstract Base Classes**: Creating interfaces with ABC
- **Abstract Methods**: Defining required methods for subclasses
- **Inheritance**: Extending base class functionality
- **Polymorphism**: Same interface for different types
- **Pattern Matching**: Modern Python control flow
- **Validation**: Multiple layers of input validation
- **String Formatting**: Advanced formatting techniques
- **Mathematical Operations**: Solving linear and quadratic equations
- **Design Patterns**: Interface and template method patterns
- **Code Organization**: Clean separation of concerns

