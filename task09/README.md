# Merge Sort Algorithm Implementation

## Technical Specification

In this project, you'll learn how to interact with data structures by sorting a list of random numbers using the Merge Sort Algorithm.

## Task Description

The task is to implement the Merge Sort algorithm to sort a list of numbers. Merge Sort is a divide-and-conquer sorting algorithm that recursively divides the array into smaller subarrays, sorts them, and then merges them back together in sorted order.

### Requirements:
- Implement a `merge_sort()` function that sorts an array in-place
- Use the divide-and-conquer approach to split the array into halves
- Recursively sort the left and right halves
- Merge the sorted halves back together in the correct order
- Handle arrays of any size, including edge cases (empty arrays, single elements)
- Display both unsorted and sorted arrays

### Example Usage:
- **Input**: `[4, 10, 6, 14, 2, 1, 8, 5]`
- **Output**: 
  ```
  Unsorted array: 
  [4, 10, 6, 14, 2, 1, 8, 5]
  Sorted array: [1, 2, 4, 5, 6, 8, 10, 14]
  ```

## Implementation Description

The implementation uses the classic Merge Sort algorithm with in-place sorting:

### 1. **Base Case**
   ```python
   if len(array) <= 1:
       return
   ```
   - If the array has 0 or 1 elements, it's already sorted
   - Return immediately without further processing
   - This is the termination condition for the recursion

### 2. **Divide Phase**
   ```python
   middle_point = len(array) // 2
   left_part = array[:middle_point]
   right_part = array[middle_point:]
   ```
   - Calculate the middle index using integer division (`//`)
   - Split the array into two halves:
     - **`left_part`**: Elements from index 0 to `middle_point - 1`
     - **`right_part`**: Elements from index `middle_point` to the end
   - Uses Python slicing to create copies of the subarrays

### 3. **Conquer Phase (Recursive Sorting)**
   ```python
   merge_sort(left_part)
   merge_sort(right_part)
   ```
   - Recursively sort both halves
   - Each recursive call further divides the subarrays until base case is reached
   - After these calls return, both `left_part` and `right_part` are sorted

### 4. **Merge Phase**
   The merge phase combines the two sorted halves back into the original array:

   **Initialization**:
   ```python
   left_array_index = 0
   right_array_index = 0
   sorted_index = 0
   ```
   - **`left_array_index`**: Tracks position in left sorted array
   - **`right_array_index`**: Tracks position in right sorted array
   - **`sorted_index`**: Tracks position in the original array being filled

   **Main Merge Loop**:
   ```python
   while left_array_index < len(left_part) and right_array_index < len(right_part):
       if left_part[left_array_index] < right_part[right_array_index]:
           array[sorted_index] = left_part[left_array_index]
           left_array_index += 1
       else:
           array[sorted_index] = right_part[right_array_index]
           right_array_index += 1
       sorted_index += 1
   ```
   - Compares elements from both sorted halves
   - Places the smaller element into the original array
   - Advances the index of the array from which the element was taken
   - Continues until one of the halves is exhausted

   **Copy Remaining Elements from Left**:
   ```python
   while left_array_index < len(left_part):
       array[sorted_index] = left_part[left_array_index]
       left_array_index += 1
       sorted_index += 1
   ```
   - If left array still has elements, copy them all
   - These are already sorted and larger than all merged elements

   **Copy Remaining Elements from Right**:
   ```python
   while right_array_index < len(right_part):
       array[sorted_index] = right_part[right_array_index]
       right_array_index += 1
       sorted_index += 1
   ```
   - If right array still has elements, copy them all
   - These are already sorted and larger than all merged elements

### 5. **Main Execution**
   ```python
   if __name__ == '__main__':
       numbers = [4, 10, 6, 14, 2, 1, 8, 5]
       print('Unsorted array: ')
       print(numbers)
       merge_sort(numbers)
       print('Sorted array: ' + str(numbers))
   ```
   - Creates a test array with unsorted numbers
   - Displays the unsorted array
   - Calls `merge_sort()` to sort the array in-place
   - Displays the sorted result

### 6. **Algorithm Details (Merge Sort)**

   Merge Sort is a stable, comparison-based sorting algorithm that works as follows:

   1. **Divide**: 
      - Split the array into two halves
      - Continue splitting recursively until each subarray has 0 or 1 elements

   2. **Conquer**:
      - Sort each subarray (trivial for 0-1 element arrays)
      - Recursively sort larger subarrays

   3. **Combine**:
      - Merge the sorted halves back together
      - Compare elements from both halves and place them in order
      - Copy any remaining elements

   **Example walkthrough** (sorting `[4, 10, 6, 14, 2, 1, 8, 5]`):
   ```
   Level 0: [4, 10, 6, 14, 2, 1, 8, 5]
            /                          \
   Level 1: [4, 10, 6, 14]          [2, 1, 8, 5]
           /          \              /          \
   Level 2: [4, 10]  [6, 14]      [2, 1]    [8, 5]
          /    \      /    \      /    \      /    \
   Level 3: [4] [10] [6] [14]   [2] [1]   [8] [5]
          \    /      \    /      \    /      \    /
   Level 2: [4, 10]  [6, 14]      [1, 2]    [5, 8]
           \          /              \          /
   Level 1: [4, 6, 10, 14]          [1, 2, 5, 8]
            \                          /
   Level 0: [1, 2, 4, 5, 6, 8, 10, 14]
   ```

### 7. **Key Features**

   - **Divide and Conquer**: 
     - Breaks problem into smaller subproblems
     - Solves each subproblem independently
     - Combines solutions to solve the original problem
   
   - **Stable Sorting**:
     - Maintains relative order of equal elements
     - Important when sorting objects with multiple attributes
   
   - **Predictable Performance**:
     - Always O(n log n) time complexity
     - Consistent performance regardless of input order
   
   - **In-Place Sorting**:
     - Modifies the original array
     - Uses additional space for temporary subarrays during recursion
   
   - **Recursive Implementation**:
     - Elegant and intuitive code structure
     - Natural expression of the divide-and-conquer approach

### 8. **Algorithm Complexity**

   - **Time Complexity**: O(n log n)
     - **Divide**: O(log n) levels of recursion
     - **Merge**: O(n) work at each level
     - **Total**: O(n log n) in all cases (best, average, worst)
   
   - **Space Complexity**: O(n)
     - Additional space for temporary subarrays
     - Maximum depth of recursion: O(log n)
     - Total space: O(n) for storing subarrays

### 9. **Edge Cases Handled**

   - **Empty array**: Base case returns immediately
   - **Single element**: Base case returns immediately (already sorted)
   - **Two elements**: Correctly sorts by comparing and swapping if needed
   - **Already sorted**: Still performs full algorithm (could be optimized)
   - **Reverse sorted**: Handles correctly
   - **Duplicate elements**: Maintains stability (relative order preserved)

### 10. **Visualization of Merge Process**

   Example: Merging `[4, 6, 10]` and `[1, 5, 8]`:
   ```
   Step 1: Compare 4 and 1 → 1 is smaller → [1, _, _, _, _, _]
   Step 2: Compare 4 and 5 → 4 is smaller → [1, 4, _, _, _, _]
   Step 3: Compare 6 and 5 → 5 is smaller → [1, 4, 5, _, _, _]
   Step 4: Compare 6 and 8 → 6 is smaller → [1, 4, 5, 6, _, _]
   Step 5: Compare 10 and 8 → 8 is smaller → [1, 4, 5, 6, 8, _]
   Step 6: Copy remaining 10 → [1, 4, 5, 6, 8, 10]
   ```

This implementation demonstrates the use of:
- **Functions**: Modular function design with recursion
- **Recursion**: Divide-and-conquer approach with recursive calls
- **Conditional Statements**: Base case check and comparison logic
- **Loops**: `while` loops for merging and copying remaining elements
- **Array Operations**: Slicing, indexing, and in-place modification
- **Divide and Conquer**: Breaking problem into smaller subproblems
- **Sorting Algorithms**: Implementation of Merge Sort
- **Data Structures**: Working with lists/arrays
- **Algorithm Design**: Recursive algorithm implementation
- **Index Management**: Tracking multiple indices during merge phase

