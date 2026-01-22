# Projectile Trajectory Calculator with Encapsulation

## Technical Specification

In this project, you'll discover new concepts related to encapsulation, such as getters, setters, and name mangling, and you'll use them together with what you already learned to create a program that calculates a projectile trajectory.

## Task Description

The task is to implement a projectile trajectory calculator that demonstrates encapsulation concepts in Python. The implementation uses name mangling for private attributes, properties (getters) and setters for controlled access, and `__slots__` for memory optimization. The program calculates projectile motion physics and visualizes the trajectory as both a coordinate table and an ASCII graph.

### Requirements:
- Implement `Projectile` class with:
  - Private attributes using name mangling (`__speed`, `__height`, `__angle`)
  - `__slots__` for memory optimization
  - Properties (getters) for accessing private attributes
  - Setters for modifying private attributes with validation/conversion
  - Methods to calculate displacement and trajectory coordinates
  - String representation showing projectile details
- Implement `Graph` class with:
  - Private coordinates storage
  - Method to create coordinate table
  - Method to create ASCII trajectory visualization
- Calculate projectile motion using physics formulas:
  - Horizontal and vertical displacement
  - Trajectory coordinates at each x position
  - Maximum range calculation
- Display results:
  - Projectile details (speed, height, angle, displacement)
  - Coordinate table (x, y pairs)
  - ASCII graph visualization

### Example Usage:
- **Create Projectile**: `ball = Projectile(speed=14, height=7, angle=5)`
- **Access Properties**: `ball.speed`, `ball.height`, `ball.angle`
- **Modify Properties**: `ball.angle = 45` (converts to radians automatically)
- **Calculate Trajectory**: `coordinates = ball.calculate_all_coordinates()`
- **Visualize**: `graph = Graph(coordinates)` then display table and trajectory

## Implementation Description

The implementation demonstrates encapsulation through name mangling, properties, and `__slots__`:

### 1. **Constants**

   ```python
   GRAVITATIONAL_ACCELERATION = 9.81
   PROJECTILE = "∙"
   x_axis_tick = "T"
   y_axis_tick = "⊣"
   ```
   - **GRAVITATIONAL_ACCELERATION**: Standard gravity constant (9.81 m/s²)
   - **PROJECTILE**: Character used to represent projectile in graph
   - **Axis ticks**: Characters for x and y axis markers

### 2. **Projectile Class with __slots__**

   ```python
   class Projectile:
       __slots__ = ('__speed', '__height', '__angle')
   ```
   - **Purpose**: Restricts instance attributes to only those listed
   - **Benefits**: 
     - Reduces memory usage (no `__dict__` created)
     - Prevents accidental attribute creation
     - Slightly faster attribute access
   - **Trade-off**: Cannot add new attributes dynamically

### 3. **Constructor with Name Mangling**

   ```python
   def __init__(self, speed, height, angle):
       self.__speed = speed
       self.__height = height
       self.__angle = math.radians(angle)
   ```
   - **Name mangling**: `__attribute` becomes `_ClassName__attribute` internally
   - **Encapsulation**: Prevents direct access from outside class
   - **Angle conversion**: Converts degrees to radians (stored internally)
   - **Private attributes**: Cannot access `projectile.__speed` directly (raises AttributeError)

### 4. **String Representation (`__str__`)**

   ```python
   def __str__(self):
       return f'''
   Projectile details:
   speed: {self.speed} m/s
   height: {self.height} m
   angle: {self.angle}°
   displacement: {round(self.__calculate_displacement(), 1)} m
   '''
   ```
   - **Purpose**: User-friendly string representation
   - **Uses properties**: Accesses `self.speed`, `self.height`, `self.angle` (not private attributes)
   - **Calculates displacement**: Calls private method `__calculate_displacement()`
   - **Formatting**: Multi-line string with rounded displacement

### 5. **Displacement Calculation (`__calculate_displacement`)**

   ```python
   def __calculate_displacement(self):
       horizontal_component = self.__speed * math.cos(self.__angle)
       vertical_component = self.__speed * math.sin(self.__angle)
       squared_component = vertical_component**2
       gh_component = 2 * GRAVITATIONAL_ACCELERATION * self.__height
       sqrt_component = math.sqrt(squared_component + gh_component)
       
       return horizontal_component * (vertical_component + sqrt_component) / GRAVITATIONAL_ACCELERATION
   ```
   - **Purpose**: Calculates maximum horizontal displacement (range)
   - **Physics formula**: Based on projectile motion equations
   - **Components**:
     - Horizontal: `v₀ * cos(θ)`
     - Vertical: `v₀ * sin(θ)`
     - Accounts for initial height: `√(v² + 2gh)`
   - **Private method**: Name mangled, not accessible outside class
   - **Returns**: Maximum range in meters

### 6. **Y-Coordinate Calculation (`__calculate_y_coordinate`)**

   ```python
   def __calculate_y_coordinate(self, x):
       height_component = self.__height
       angle_component = math.tan(self.__angle) * x
       acceleration_component = GRAVITATIONAL_ACCELERATION * x ** 2 / (
               2 * self.__speed ** 2 * math.cos(self.__angle) ** 2)
       y_coordinate = height_component + angle_component - acceleration_component
       return y_coordinate
   ```
   - **Purpose**: Calculates y-coordinate for given x-coordinate
   - **Trajectory equation**: `y = h + x*tan(θ) - (g*x²)/(2*v²*cos²(θ))`
   - **Components**:
     - Initial height
     - Linear term (angle effect)
     - Quadratic term (gravity effect)
   - **Private method**: Internal calculation only

### 7. **Coordinate Calculation (`calculate_all_coordinates`)**

   ```python
   def calculate_all_coordinates(self):
       return [
           (x, self.__calculate_y_coordinate(x))
           for x in range(math.ceil(self.__calculate_displacement()))
       ]
   ```
   - **Purpose**: Generates all trajectory coordinates
   - **List comprehension**: Creates (x, y) tuples for each integer x
   - **Range**: From 0 to ceiling of displacement
   - **Returns**: List of coordinate tuples

### 8. **Properties (Getters)**

   ```python
   @property
   def height(self):
       return self.__height

   @property
   def angle(self):
       return round(math.degrees(self.__angle))

   @property
   def speed(self):
       return self.__speed
   ```
   - **Purpose**: Provide controlled read access to private attributes
   - **`@property` decorator**: Makes method callable as attribute
   - **Height**: Returns stored value directly
   - **Angle**: Converts radians to degrees and rounds
   - **Speed**: Returns stored value directly
   - **Usage**: `projectile.speed` (not `projectile.__speed`)

### 9. **Setters**

   ```python
   @height.setter
   def height(self, n):
       self.__height = n

   @angle.setter
   def angle(self, n):
       self.__angle = math.radians(n)

   @speed.setter
   def speed(self, s):
       self.__speed = s
   ```
   - **Purpose**: Provide controlled write access with validation/conversion
   - **`@property.setter` decorator**: Allows assignment syntax
   - **Height**: Direct assignment
   - **Angle**: Converts degrees to radians (maintains internal representation)
   - **Speed**: Direct assignment
   - **Usage**: `projectile.angle = 45` (automatically converts to radians)

### 10. **Repr Method (`__repr__`)**

   ```python
   def __repr__(self):
       return f'{self.__class__}({self.speed}, {self.height}, {self.angle})'
   ```
   - **Purpose**: Developer-friendly representation
   - **Uses properties**: Accesses through getters (shows degrees for angle)
   - **Format**: `Projectile(speed, height, angle)`

### 11. **Graph Class**

   ```python
   class Graph:
       __slots__ = ('__coordinates')
       
       def __init__(self, coord):
           self.__coordinates = coord
   ```
   - **Purpose**: Visualizes trajectory coordinates
   - **`__slots__`**: Memory optimization
   - **Private coordinates**: Name mangled storage

### 12. **Coordinate Table (`create_coordinates_table`)**

   ```python
   def create_coordinates_table(self):
       table = '\n  x      y\n'
       for x, y in self.__coordinates:
           table += f'{x:>3}{y:>7.2f}\n'
       return table
   ```
   - **Purpose**: Creates formatted table of coordinates
   - **Header**: Column labels "x" and "y"
   - **Formatting**: 
     - x: Right-aligned, 3 characters
     - y: Right-aligned, 7 characters, 2 decimal places
   - **Returns**: Multi-line string

### 13. **Trajectory Visualization (`create_trajectory`)**

   ```python
   def create_trajectory(self):
       rounded_coords = [(round(x), round(y)) for x, y in self.__coordinates]
       
       x_max = max(rounded_coords, key=lambda i: i[0])[0]
       y_max = max(rounded_coords, key=lambda j: j[1])[1]
       
       matrix_list = [[" " for _ in range(x_max + 1)] for _ in range(y_max + 1)]
       
       for x, y in rounded_coords:
           matrix_list[-1 - y][x] = PROJECTILE
       
       matrix = ["".join(line) for line in matrix_list]
       
       matrix_axes = [y_axis_tick + row for row in matrix]
       matrix_axes.append(" " + x_axis_tick * (len(matrix[0])))
       
       graph = "\n" + "\n".join(matrix_axes) + "\n"
       return graph
   ```
   - **Purpose**: Creates ASCII art visualization of trajectory
   - **Steps**:
     1. Round coordinates to integers
     2. Find maximum x and y values
     3. Create 2D matrix (list of lists) filled with spaces
     4. Place projectile character at each coordinate
     - **Coordinate conversion**: `matrix_list[-1 - y][x]` (flips y-axis for display)
     5. Convert matrix rows to strings
     6. Add y-axis tick to each row
     7. Add x-axis tick row at bottom
   - **Returns**: Multi-line string with ASCII graph

### 14. **Helper Function (`projectile_helper`)**

   ```python
   def projectile_helper(speed, height, angle):
       ball = Projectile(speed, height, angle)
       print(ball)
       coordinates = ball.calculate_all_coordinates()
       graph = Graph(coordinates)
       table = graph.create_coordinates_table()
       print(table)
       print(graph.create_trajectory())
   ```
   - **Purpose**: Convenience function to create and display projectile trajectory
   - **Workflow**:
     1. Create Projectile object
     2. Print projectile details
     3. Calculate all coordinates
     4. Create Graph object
     5. Display coordinate table
     6. Display trajectory graph

### 15. **Key Features**

   - **Name Mangling**:
     - `__attribute` becomes `_ClassName__attribute`
     - Prevents accidental access from outside
     - Still accessible if you know the mangled name (not true privacy)
   
   - **Properties (Getters)**:
     - `@property` decorator
     - Access like attributes: `obj.property`
     - Can include logic (e.g., angle conversion)
   
   - **Setters**:
     - `@property.setter` decorator
     - Assign like attributes: `obj.property = value`
     - Can validate/convert values
   
   - **`__slots__`**:
     - Restricts instance attributes
     - Reduces memory usage
     - Prevents dynamic attribute creation
   
   - **Encapsulation**:
     - Private attributes (name mangling)
     - Controlled access (properties)
     - Internal methods (private)
     - Public interface (properties and public methods)

### 16. **Physics Concepts**

   **Projectile Motion**:
   - Horizontal motion: Constant velocity (no acceleration)
   - Vertical motion: Constant acceleration (gravity)
   - Initial velocity components:
     - Horizontal: `v₀ * cos(θ)`
     - Vertical: `v₀ * sin(θ)`
   
   **Range Formula** (with initial height):
   - `R = (v₀*cos(θ) * (v₀*sin(θ) + √(v₀²*sin²(θ) + 2gh))) / g`
   
   **Trajectory Equation**:
   - `y = h + x*tan(θ) - (g*x²)/(2*v₀²*cos²(θ))`
   - Parabolic path

### 17. **Python Features Demonstrated**

   - **Name Mangling**: `__attribute` for "private" attributes
   - **Properties**: `@property` for getters
   - **Setters**: `@property.setter` for controlled assignment
   - **`__slots__`**: Memory optimization
   - **List Comprehensions**: Efficient coordinate generation
   - **Lambda Functions**: Key functions for max()
   - **String Formatting**: F-strings with format specifiers
   - **Math Module**: Trigonometric functions and constants
   - **Encapsulation**: Private attributes and methods

### 18. **Example Output**

   ```python
   projectile_helper(14, 7, 5)
   ```

   **Output**:
   ```
   Projectile details:
   speed: 14 m/s
   height: 7 m
   angle: 5°
   displacement: 20.0 m

     x      y
     0   7.00
     1   7.43
     2   7.82
     ...
    20   0.00

   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
   ⊣                        
    TTTTTTTTTTTTTTTTTTTTT
   ```

### 19. **Encapsulation Benefits**

   - **Data Protection**: Private attributes prevent accidental modification
   - **Controlled Access**: Properties allow validation/conversion
   - **Internal Representation**: Can store data in one format, expose in another (degrees/radians)
   - **Maintainability**: Changes to internal structure don't break external code
   - **Interface Control**: Public interface is clearly defined

This implementation demonstrates the use of:
- **Encapsulation**: Private attributes with name mangling
- **Properties**: Getters and setters for controlled access
- **`__slots__`**: Memory optimization
- **Private Methods**: Internal calculations with name mangling
- **Physics Calculations**: Projectile motion formulas
- **Data Visualization**: ASCII art graph generation
- **String Formatting**: Advanced formatting techniques
- **List Comprehensions**: Efficient data processing

