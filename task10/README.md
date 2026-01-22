# Sudoku Solver Implementation

## Technical Specification

Classes and objects are important programming concepts. These Object-Oriented Programming tools help developers to achieve code modularity, abstraction, and readability. And they promote reusability.

In this Sudoku Solver project, you'll learn how to use classes and objects to build a Sudoku grid and to solve a Sudoku puzzle.

## Task Description

The task is to implement a Sudoku solver using Object-Oriented Programming principles. The implementation uses a `Board` class to represent a 9x9 Sudoku grid and provides methods to validate moves and solve the puzzle using a backtracking algorithm.

### Requirements:
- Create a `Board` class to represent a 9x9 Sudoku grid
- Initialize the board with a 2D list (9x9 grid) where 0 represents empty cells
- Display the board in a readable format (empty cells shown as '*')
- Find the first empty cell in the grid
- Validate if a number can be placed in a specific position by checking:
  - Row constraints (number not already in the row)
  - Column constraints (number not already in the column)
  - 3x3 square constraints (number not already in the 3x3 box)
- Solve the Sudoku puzzle using backtracking algorithm
- Handle unsolvable puzzles gracefully
- Display both the initial puzzle and the solved puzzle

### Example Usage:
- **Input**: A 9x9 grid with some numbers filled and 0s for empty cells
- **Output**: 
  ```
  Puzzle to solve:
  * * 2 * * 8 * * *
  * * * * * 3 7 6 2
  4 3 * * * * 8 * *
  * 5 * * 3 * * 9 *
  * 4 * * * * * 2 6
  * * * 4 6 7 * * *
  * 8 6 7 * 4 * * *
  * * * 5 1 9 * * 8
  1 7 * * * 6 * * 5
  
  Solved puzzle:
  [solved grid]
  ```

## Implementation Description

The implementation uses Object-Oriented Programming with a `Board` class and a backtracking algorithm to solve Sudoku puzzles:

### 1. **Board Class Structure**

   The `Board` class encapsulates all Sudoku-related functionality:
   ```python
   class Board:
       def __init__(self, board):
           self.board = board
   ```
   - **`__init__`**: Constructor that initializes the board with a 2D list
   - **`self.board`**: Instance variable storing the 9x9 grid
   - Each cell contains a number (1-9) or 0 (empty)

### 2. **String Representation (`__str__`)**

   ```python
   def __str__(self):
       board_str = ''
       for row in self.board:
           row_str = [str(i) if i else '*' for i in row]
           board_str += ' '.join(row_str)
           board_str += '\n'
       return board_str
   ```
   - Converts the board to a human-readable string format
   - **List comprehension**: `[str(i) if i else '*' for i in row]` converts numbers to strings, empty cells (0) to '*'
   - Joins each row with spaces and adds newlines
   - Enables printing the board directly: `print(gameboard)`

### 3. **Finding Empty Cells (`find_empty_cell`)**

   ```python
   def find_empty_cell(self):
       for row, contents in enumerate(self.board):
           try:
               col = contents.index(0)
               return row, col
           except ValueError:
               pass
       return None
   ```
   - **Purpose**: Locates the first empty cell (value 0) in the grid
   - **Iteration**: Uses `enumerate()` to get both row index and row contents
   - **Error handling**: Uses `try-except` to handle `ValueError` when 0 is not found in a row
   - **Return**: Returns `(row, col)` tuple if empty cell found, `None` if board is complete
   - **Search order**: Top-to-bottom, left-to-right (row-major order)

### 4. **Row Validation (`valid_in_row`)**

   ```python
   def valid_in_row(self, row, num):
       return num not in self.board[row]
   ```
   - **Purpose**: Checks if a number can be placed in a specific row
   - **Logic**: Uses `in` operator to check if number already exists in the row
   - **Returns**: `True` if number is not in the row (valid), `False` otherwise

### 5. **Column Validation (`valid_in_col`)**

   ```python
   def valid_in_col(self, col, num):
       return all(self.board[row][col] != num for row in range(9))
   ```
   - **Purpose**: Checks if a number can be placed in a specific column
   - **Generator expression**: `(self.board[row][col] != num for row in range(9))` checks all 9 rows
   - **`all()` function**: Returns `True` only if number is not found in any row of the column
   - **Returns**: `True` if number is not in the column (valid), `False` otherwise

### 6. **3x3 Square Validation (`valid_in_square`)**

   ```python
   def valid_in_square(self, row, col, num):
       row_start = (row // 3) * 3
       col_start = (col // 3) * 3
       for row_no in range(row_start, row_start + 3):
           for col_no in range(col_start, col_start + 3):
               if self.board[row_no][col_no] == num:
                   return False
       return True
   ```
   - **Purpose**: Checks if a number can be placed in the 3x3 box containing the cell
   - **Box calculation**: 
     - `row_start = (row // 3) * 3`: Determines which 3-row block (0-2, 3-5, or 6-8)
     - `col_start = (col // 3) * 3`: Determines which 3-column block
   - **Nested loops**: Iterates through all 9 cells in the 3x3 box
   - **Early exit**: Returns `False` immediately if number is found
   - **Returns**: `True` if number is not in the box (valid), `False` otherwise

### 7. **Combined Validation (`is_valid`)**

   ```python
   def is_valid(self, empty, num):
       row, col = empty
       valid_in_row = self.valid_in_row(row, num)
       valid_in_col = self.valid_in_col(col, num)
       valid_in_square = self.valid_in_square(row, col, num)
       return all([valid_in_row, valid_in_col, valid_in_square])
   ```
   - **Purpose**: Checks all three Sudoku constraints for a number placement
   - **Tuple unpacking**: `row, col = empty` extracts coordinates from the tuple
   - **Multiple validations**: Calls all three validation methods
   - **`all()` function**: Returns `True` only if all three validations pass
   - **Returns**: `True` if number can be placed (valid in row, column, and square)

### 8. **Backtracking Solver (`solver`)**

   ```python
   def solver(self):
       if (next_empty := self.find_empty_cell()) is None:
           return True
       for guess in range(1, 10):
           if self.is_valid(next_empty, guess):
               row, col = next_empty
               self.board[row][col] = guess
               if self.solver():
                   return True
               self.board[row][col] = 0
       return False
   ```
   - **Purpose**: Solves the Sudoku puzzle using backtracking (recursive depth-first search)
   - **Base case**: If no empty cell found (`None`), puzzle is solved, return `True`
   - **Walrus operator**: `(next_empty := self.find_empty_cell())` assigns and checks in one line
   - **Trial and error**: Tries numbers 1-9 for the empty cell
   - **Validation**: Only proceeds if number is valid (doesn't violate constraints)
   - **Recursive call**: Places number and recursively solves the rest
   - **Backtracking**: If recursive call fails (`False`), resets cell to 0 and tries next number
   - **Return values**:
     - `True`: Puzzle solved successfully
     - `False`: No valid number found for current cell (backtrack needed)

### 9. **Main Solver Function (`solve_sudoku`)**

   ```python
   def solve_sudoku(board):
       gameboard = Board(board)
       print(f'Puzzle to solve:\n{gameboard}')
       if gameboard.solver():
           print(f'Solved puzzle:\n{gameboard}')
       else:
           print('The provided puzzle is unsolvable.')
       return gameboard
   ```
   - **Purpose**: Wrapper function to create board, solve, and display results
   - **Object creation**: Instantiates `Board` class with the input grid
   - **Display initial state**: Shows the puzzle before solving
   - **Solve attempt**: Calls `solver()` method
   - **Display results**: Shows solved puzzle or error message
   - **Return**: Returns the `Board` object (may be solved or unsolved)

### 10. **Example Puzzle**

   ```python
   puzzle = [
     [0, 0, 2, 0, 0, 8, 0, 0, 0],
     [0, 0, 0, 0, 0, 3, 7, 6, 2],
     [4, 3, 0, 0, 0, 0, 8, 0, 0],
     [0, 5, 0, 0, 3, 0, 0, 9, 0],
     [0, 4, 0, 0, 0, 0, 0, 2, 6],
     [0, 0, 0, 4, 6, 7, 0, 0, 0],
     [0, 8, 6, 7, 0, 4, 0, 0, 0],
     [0, 0, 0, 5, 1, 9, 0, 0, 8],
     [1, 7, 0, 0, 0, 6, 0, 0, 5]
   ]
   solve_sudoku(puzzle)
   ```
   - Defines a valid Sudoku puzzle with some pre-filled numbers
   - Calls the solver function to solve and display the puzzle

### 11. **Backtracking Algorithm Details**

   The backtracking algorithm works as follows:

   1. **Find empty cell**: Locate the first empty cell (0) in the grid
   
   2. **Try numbers**: For each number 1-9:
      - Check if number is valid (row, column, 3x3 box)
      - If valid:
        - Place the number
        - Recursively solve the rest of the puzzle
        - If recursion succeeds: puzzle solved!
        - If recursion fails: remove number (backtrack) and try next
   
   3. **Base case**: If no empty cells remain, puzzle is solved
   
   4. **Failure case**: If no valid number works for current cell, return False to backtrack

   **Example walkthrough** (simplified):
   - Find first empty: (0,0)
   - Try 1: Valid? Check row, column, box → If valid, place and recurse
   - If recursion fails, try 2, then 3, etc.
   - When a valid path is found, all recursive calls return True
   - If all numbers fail, backtrack to previous cell

### 12. **Key Features**

   - **Object-Oriented Design**: 
     - Encapsulates board state and operations in a class
     - Promotes code reusability and modularity
     - Clear separation of concerns
   
   - **Backtracking Algorithm**:
     - Systematic trial-and-error approach
     - Guarantees finding solution if one exists
     - Handles unsolvable puzzles gracefully
   
   - **Validation System**:
     - Three independent validation methods
     - Combined validation ensures all Sudoku rules
     - Efficient constraint checking
   
   - **User-Friendly Display**:
     - Custom `__str__` method for readable output
     - Shows empty cells as '*' for clarity
     - Displays both initial and solved states

### 13. **Object-Oriented Programming Concepts Used**

   - **Classes**: `Board` class defines the structure
   - **Objects**: `gameboard = Board(board)` creates an instance
   - **Instance Variables**: `self.board` stores the grid state
   - **Instance Methods**: All methods operate on `self.board`
   - **Special Methods**: `__str__` for string representation
   - **Encapsulation**: Board state and operations are bundled together
   - **Abstraction**: Users interact with methods, not internal representation

### 14. **Algorithm Complexity**

   - **Time Complexity**: O(9^m) where m is number of empty cells
     - In worst case, tries all 9 possibilities for each empty cell
     - Backtracking prunes invalid branches, improving average case
     - Typically much faster than worst case due to constraint checking
   
   - **Space Complexity**: O(1) additional space
     - Modifies board in-place
     - Recursion stack depth = number of empty cells (at most 81)
     - No additional data structures needed

### 15. **Edge Cases Handled**

   - **Complete board**: Returns immediately if no empty cells
   - **Unsolvable puzzle**: Detects when no valid solution exists
   - **Invalid initial state**: Validation prevents invalid placements
   - **Multiple solutions**: Finds one valid solution (first found)
   - **Empty board**: Can solve a completely empty grid

### 16. **Python Features Demonstrated**

   - **Classes and Objects**: Core OOP implementation
   - **Special Methods**: `__str__` for string conversion
   - **List Comprehensions**: Used in `__str__` method
   - **Generator Expressions**: Used in `valid_in_col`
   - **Walrus Operator**: `:=` in `solver()` method (Python 3.8+)
   - **Tuple Unpacking**: `row, col = empty`
   - **Recursion**: Backtracking algorithm implementation
   - **Exception Handling**: `try-except` in `find_empty_cell`
   - **Built-in Functions**: `enumerate()`, `all()`, `range()`
   - **F-strings**: String formatting in `solve_sudoku`

This implementation demonstrates the use of:
- **Classes**: Defining the `Board` class structure
- **Objects**: Creating and using `Board` instances
- **Instance Methods**: Methods that operate on object state
- **Special Methods**: `__str__` for custom string representation
- **Encapsulation**: Bundling data and methods together
- **Abstraction**: Hiding implementation details behind methods
- **Recursion**: Backtracking algorithm using recursive calls
- **List Operations**: Iteration, indexing, and modification
- **Control Flow**: Conditionals, loops, and recursion
- **Error Handling**: Try-except for graceful error handling
- **Algorithm Design**: Backtracking for constraint satisfaction problems

