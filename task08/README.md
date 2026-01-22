# Tower of Hanoi - Recursive Solution

## Technical Specification

In this project, you'll start with a loop-based approach to solving the tower of Hanoi mathematical puzzle. Then you'll learn how to implement a recursive solution.

## Task Description

The task is to implement the Tower of Hanoi puzzle solver using recursion. The Tower of Hanoi is a classic mathematical puzzle that involves moving a stack of disks from one rod to another, following specific rules, using a third rod as auxiliary.

### Requirements:
- Represent three rods (A, B, C) as lists
- Initialize rod A with a stack of disks (largest at bottom, smallest at top)
- Implement a recursive function to move disks from source to target
- Follow the rules:
  - Only one disk can be moved at a time
  - Only the top disk of a stack can be moved
  - A larger disk cannot be placed on top of a smaller disk
- Display the state of all rods after each move
- Use recursion to break down the problem into smaller subproblems

### Example Usage:
- **Number of disks**: 5
- **Initial state**: A = [5, 4, 3, 2, 1], B = [], C = []
- **Goal**: Move all disks from A to C
- **Output**: Shows the state of rods after each move

## Implementation Description

The implementation uses a recursive approach to solve the Tower of Hanoi puzzle:

### 1. **Initialization**
   ```python
   NUMBER_OF_DISKS = 5
   A = list(range(NUMBER_OF_DISKS, 0, -1))
   B = []
   C = []
   ```
   - **`NUMBER_OF_DISKS`**: Configurable number of disks (default: 5)
   - **`A`**: Source rod initialized with disks
     - `list(range(NUMBER_OF_DISKS, 0, -1))` creates `[5, 4, 3, 2, 1]`
     - Largest disk (5) at index 0 (bottom), smallest (1) at end (top)
   - **`B`**: Auxiliary rod (empty list)
   - **`C`**: Target rod (empty list)
   - Lists represent rods, where the end of the list is the top

### 2. **move(n, source, auxiliary, target)**
   This recursive function implements the Tower of Hanoi algorithm:

   **Parameters**:
   - `n`: Number of disks to move
   - `source`: Source rod (list)
   - `auxiliary`: Auxiliary rod (list)
   - `target`: Target rod (list)

   **Base Case**:
   ```python
   if n <= 0:
       return
   ```
   - Terminates recursion when no disks remain to move
   - Prevents infinite recursion

   **Recursive Solution - Step 1: Move n-1 disks out of the way**:
   ```python
   move(n - 1, source, target, auxiliary)
   ```
   - Recursively move the top `n-1` disks from `source` to `auxiliary`
   - Uses `target` as the temporary auxiliary rod
   - This clears the top disks so we can access the bottom disk

   **Move the nth disk**:
   ```python
   target.append(source.pop())
   ```
   - Moves the largest remaining disk (the nth disk) from `source` to `target`
   - `source.pop()` removes and returns the last element (top disk)
   - `target.append()` adds it to the target rod
   - This is the actual disk movement

   **Display Progress**:
   ```python
   print(A, B, C, '\n')
   ```
   - Prints the current state of all three rods
   - Shows the progress after each disk movement
   - Helps visualize the solution

   **Recursive Solution - Step 2: Move n-1 disks to target**:
   ```python
   move(n - 1, auxiliary, source, target)
   ```
   - Recursively move the `n-1` disks from `auxiliary` to `target`
   - Uses `source` as the temporary auxiliary rod
   - Completes the movement of all `n` disks

### 3. **Main Execution**
   ```python
   move(NUMBER_OF_DISKS, A, B, C)
   ```
   - Initiates the recursive solution
   - Moves all disks from rod A (source) to rod C (target)
   - Uses rod B as auxiliary

### 4. **Algorithm Details (Recursive Strategy)**

   The recursive solution follows this strategy:

   **To move n disks from source to target**:
   1. Move `n-1` disks from source to auxiliary (using target as temp)
   2. Move the largest disk (nth) from source to target
   3. Move `n-1` disks from auxiliary to target (using source as temp)

   **Why this works**:
   - Breaks the problem into smaller subproblems
   - Each recursive call handles one fewer disk
   - Base case (n=0) handles the trivial case
   - The algorithm naturally ensures rules are followed

   **Example walkthrough** (for 3 disks):
   - **Initial**: A=[3,2,1], B=[], C=[]
   - **Move 2 disks A→B**: 
     - Move 1 disk A→C: A=[3,2], B=[], C=[1]
     - Move disk A→B: A=[3], B=[2], C=[1]
     - Move 1 disk C→B: A=[3], B=[2,1], C=[]
   - **Move disk A→C**: A=[], B=[2,1], C=[3]
   - **Move 2 disks B→C**:
     - Move 1 disk B→A: A=[1], B=[2], C=[3]
     - Move disk B→C: A=[1], B=[], C=[3,2]
     - Move 1 disk A→C: A=[], B=[], C=[3,2,1]
   - **Final**: A=[], B=[], C=[3,2,1]

### 5. **Key Features**

   - **Recursive Solution**: 
     - Elegant divide-and-conquer approach
     - Breaks complex problem into simpler subproblems
     - Natural fit for the Tower of Hanoi puzzle
   
   - **List Operations**:
     - Uses `pop()` to remove top disk (last element)
     - Uses `append()` to add disk to top (end of list)
     - Efficient stack operations
   
   - **Visualization**:
     - Prints rod states after each move
     - Helps understand the algorithm's progress
     - Useful for debugging and learning
   
   - **Flexible Configuration**:
     - `NUMBER_OF_DISKS` can be changed
     - Works for any number of disks
     - Algorithm scales automatically

### 6. **Recursion vs Iteration**

   **Recursive Approach** (used in this implementation):
   - More intuitive for this problem
   - Naturally expresses the divide-and-conquer strategy
   - Cleaner code structure
   - Easier to understand the algorithm logic

   **Iterative Approach** (alternative):
   - Uses explicit loops and stack data structure
   - More complex to implement
   - Better memory control
   - Can be more efficient for very large numbers of disks

### 7. **Mathematical Properties**

   - **Number of moves**: 2^n - 1 for n disks
     - 3 disks: 7 moves
     - 5 disks: 31 moves
     - Exponential growth
   
   - **Time Complexity**: O(2^n)
     - Each disk movement requires exponential number of operations
   
   - **Space Complexity**: O(n)
     - Recursion depth equals number of disks
     - Each recursive call uses stack space

### 8. **Usage Examples**

   ```python
   # Solve with 3 disks
   NUMBER_OF_DISKS = 3
   A = list(range(3, 0, -1))  # [3, 2, 1]
   B = []
   C = []
   move(3, A, B, C)
   # Output: Shows all intermediate states
   
   # Solve with 1 disk (trivial case)
   NUMBER_OF_DISKS = 1
   A = [1]
   B = []
   C = []
   move(1, A, B, C)
   # Output: A=[], B=[], C=[1]
   ```

### 9. **How Recursion Works Here**

   **Call Stack Example** (for 2 disks):
   ```
   move(2, A, B, C)
   ├─ move(1, A, C, B)  # Move top disk to auxiliary
   │  └─ (base case, move disk A→B)
   ├─ (move disk A→C)
   └─ move(1, B, A, C)  # Move disk from auxiliary to target
      └─ (base case, move disk B→C)
   ```

   **Key Insight**:
   - Each recursive call handles one fewer disk
   - The function "trusts" that smaller subproblems will be solved correctly
   - Base case handles the simplest scenario (0 or 1 disk)

### 10. **Rules Enforcement**

   The recursive algorithm naturally enforces the rules:
   - **Only top disk moves**: `pop()` always removes the last element
   - **Larger on smaller prevented**: Recursive structure ensures proper ordering
   - **One disk at a time**: Each `pop()` and `append()` moves exactly one disk

### 11. **Edge Cases Handled**

   - **n = 0**: Base case returns immediately
   - **n = 1**: Single recursive call, then direct move
   - **Empty source**: Handled by base case
   - **Already solved**: Algorithm still executes (no-op moves)

This implementation demonstrates the use of:
- **Variables**: Storing rod states and disk counts
- **Functions**: Recursive function design
- **Recursion**: Divide-and-conquer problem solving
- **Lists**: Using lists as stacks (LIFO data structure)
- **List Methods**: `pop()` and `append()` for stack operations
- **Conditional Statements**: Base case checking
- **Algorithm Design**: Recursive algorithm implementation
- **Mathematical Puzzles**: Solving classic problems with recursion
- **Problem Decomposition**: Breaking complex problems into simpler ones
- **Stack Operations**: Implementing stack behavior with lists
