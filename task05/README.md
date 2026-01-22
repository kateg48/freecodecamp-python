# Square Root Using Bisection Method

## Technical Specification

Numerical methods are used to approximate solutions to mathematical problems that are difficult or impossible to solve analytically.

In this project, you will explore the numerical method of bisection to find the square root of a number by iteratively narrowing down the possible range of values that contain the square root.

## Task Description

The task is to implement the bisection method (also known as binary search method) to approximate the square root of a given number. This numerical method is particularly useful when analytical solutions are difficult to obtain, and it provides a systematic approach to finding roots of equations.

### Requirements:
- Implement a function that finds the square root of a number using the bisection method
- Handle edge cases:
  - Negative numbers (raise an error)
  - Zero (return 0)
  - One (return 1)
- Use configurable tolerance for convergence (default: 1e-7)
- Set a maximum number of iterations to prevent infinite loops (default: 100)
- Iteratively narrow down the search range by bisecting intervals
- Check convergence by comparing the square of the midpoint with the target
- Provide informative output messages for the result

### Example Usage:
- **Input**: `16`
- **Output**: `The square root of 16 is approximately 4.0`
- **Input**: `2`
- **Output**: `The square root of 2 is approximately 1.414213562373095`

## Implementation Description

The implementation uses the bisection method algorithm to find square roots through iterative approximation:

### 1. **square_root_bisection(square_target, tolerance=1e-7, max_iterations=100)**
   This function implements the core bisection algorithm:

   **Parameters**:
   - `square_target`: The number whose square root we want to find
   - `tolerance`: The acceptable error margin (default: 1e-7)
   - `max_iterations`: Maximum number of iterations to prevent infinite loops (default: 100)

   **Edge Case Handling**:
   ```python
   if square_target < 0:
       raise ValueError('Square root of negative number is not defined in real numbers')
   ```
   - Validates that the input is non-negative
   - Raises a `ValueError` for negative numbers

   ```python
   if square_target == 1:
       root = 1
   elif square_target == 0:
       root = 0
   ```
   - Handles trivial cases where the square root is known exactly
   - Returns immediately for these special cases

   **Initialization**:
   ```python
   low = 0
   high = max(1, square_target)
   ```
   - Sets the lower bound to 0
   - Sets the upper bound to the maximum of 1 and the target (ensures we have a valid range)
   - For numbers less than 1, the square root is between 0 and 1
   - For numbers greater than 1, the square root is between 0 and the target

   **Bisection Loop**:
   ```python
   for _ in range(max_iterations):
       mid = (low + high) / 2
       square_mid = mid**2
   ```
   - Iterates up to `max_iterations` times
   - Calculates the midpoint of the current interval
   - Computes the square of the midpoint

   **Convergence Check**:
   ```python
   if abs(square_mid - square_target) < tolerance:
       root = mid
       break
   ```
   - Checks if the square of the midpoint is within tolerance of the target
   - If yes, the algorithm has converged and we've found the root
   - Breaks out of the loop

   **Range Adjustment**:
   ```python
   elif square_mid < square_target:
       low = mid
   else:
       high = mid
   ```
   - If `square_mid < square_target`: The root is in the upper half, so move `low` to `mid`
   - If `square_mid > square_target`: The root is in the lower half, so move `high` to `mid`
   - This narrows down the search interval by half in each iteration

   **Error Handling**:
   ```python
   if root is None:
       print(f"Failed to converge within {max_iterations} iterations.")
   ```
   - Checks if convergence was achieved
   - Prints an error message if the maximum iterations were reached without convergence

   **Output**:
   ```python
   print(f'The square root of {square_target} is approximately {root}')
   ```
   - Displays the result with the target number and approximate root

### 2. **Main Execution**
   ```python
   N = 16
   square_root_bisection(N)
   ```
   - Demonstrates the function with an example value
   - Calls the function to find the square root of 16

### 3. **Algorithm Details**

   The bisection method works as follows:

   1. **Initial Setup**: 
      - Define an interval `[low, high]` that contains the square root
      - For numbers ≥ 1: `[0, square_target]`
      - For numbers < 1: `[0, 1]`

   2. **Iteration Process**:
      - Calculate the midpoint: `mid = (low + high) / 2`
      - Compute `square_mid = mid²`
      - Compare `square_mid` with `square_target`

   3. **Convergence Check**:
      - If `|square_mid - square_target| < tolerance`: Found the root!
      - Otherwise, continue narrowing the interval

   4. **Interval Narrowing**:
      - If `square_mid < square_target`: Root is in `[mid, high]`, so set `low = mid`
      - If `square_mid > square_target`: Root is in `[low, mid]`, so set `high = mid`

   5. **Repeat**: Continue until convergence or maximum iterations reached

   **Example walkthrough** (for `square_target = 16`):
   - Initial: `low = 0`, `high = 16`
   - Iteration 1: `mid = 8`, `8² = 64 > 16` → `high = 8`
   - Iteration 2: `mid = 4`, `4² = 16 = 16` → Converged! Root = 4

   **Example walkthrough** (for `square_target = 2`):
   - Initial: `low = 0`, `high = 2`
   - Iteration 1: `mid = 1`, `1² = 1 < 2` → `low = 1`
   - Iteration 2: `mid = 1.5`, `1.5² = 2.25 > 2` → `high = 1.5`
   - Iteration 3: `mid = 1.25`, `1.25² = 1.5625 < 2` → `low = 1.25`
   - Iteration 4: `mid = 1.375`, `1.375² = 1.890625 < 2` → `low = 1.375`
   - ... continues until convergence within tolerance

### 4. **Key Features**

   - **Bisection Method**: 
     - Systematic approach to finding roots
     - Guaranteed to converge if a root exists in the interval
     - Each iteration halves the search space
   
   - **Error Handling**:
     - Validates input (negative numbers)
     - Handles edge cases (0 and 1)
     - Prevents infinite loops with maximum iterations
     - Provides informative error messages
   
   - **Configurable Parameters**:
     - `tolerance`: Controls precision of the result
     - `max_iterations`: Prevents excessive computation
   
   - **Convergence Detection**:
     - Checks if the square of the midpoint is within tolerance
     - Stops when the desired accuracy is achieved
   
   - **Efficient Search**:
     - Binary search approach reduces search space by half each iteration
     - Logarithmic time complexity: O(log n) where n is the range size

### 5. **Mathematical Background**

   The bisection method is based on the Intermediate Value Theorem:
   - If a continuous function changes sign over an interval, it must have a root in that interval
   - For `f(x) = x² - target`, we're finding where `f(x) = 0`
   - The method repeatedly bisects the interval and selects the subinterval containing the root

### 6. **Usage Examples**

   ```python
   # Find square root of 16
   square_root_bisection(16)
   # Output: The square root of 16 is approximately 4.0
   
   # Find square root of 2 with custom tolerance
   square_root_bisection(2, tolerance=1e-10)
   # Output: The square root of 2 is approximately 1.414213562373095
   
   # Find square root of 0.25 (number less than 1)
   square_root_bisection(0.25)
   # Output: The square root of 0.25 is approximately 0.5
   
   # Error case
   square_root_bisection(-4)
   # Raises: ValueError: Square root of negative number is not defined in real numbers
   ```

### 7. **Advantages of Bisection Method**

   - **Guaranteed Convergence**: If a root exists in the interval, the method will find it
   - **Simple Implementation**: Easy to understand and implement
   - **Robust**: Works well for continuous functions
   - **Predictable**: Number of iterations can be estimated based on desired precision

### 8. **Limitations**

   - **Slow Convergence**: Linear convergence rate (each iteration halves the error)
   - **Requires Bracket**: Needs an interval that contains the root
   - **Single Root**: Finds one root at a time
   - **Continuous Function**: Requires the function to be continuous

This implementation demonstrates the use of:
- **Variables**: Storing bounds, midpoints, and intermediate calculations
- **Functions**: Modular function design with parameters and return values
- **Loops**: `for` loop for iterative approximation
- **Conditional Statements**: `if-elif-else` for convergence checks and range adjustments
- **Error Handling**: Input validation and convergence failure detection
- **Numerical Methods**: Implementation of a mathematical algorithm
- **Iterative Algorithms**: Repeated refinement until convergence
- **Mathematical Operations**: Exponentiation, absolute value, comparisons
- **Default Parameters**: Function parameters with default values
- **Algorithm Design**: Systematic approach to problem-solving
