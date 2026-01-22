# Luhn Algorithm Implementation

## Technical Specification

The Luhn Algorithm is widely used for error-checking in various applications, such as verifying credit card numbers.

By building this project, you'll gain experience working with numerical computations and string manipulation.

## Task Description

The task is to implement the Luhn Algorithm (also known as the "modulus 10" algorithm) to verify credit card numbers. This algorithm is used to validate identification numbers, including credit card numbers, IMEI numbers, and various other identification codes.

### Requirements:
- Implement a function that verifies if a credit card number is valid using the Luhn Algorithm
- Handle formatted card numbers (with dashes and spaces) by removing formatting characters
- Process digits from right to left (reversed order)
- Sum odd-positioned digits (1st, 3rd, 5th, etc. from the right) directly
- For even-positioned digits (2nd, 4th, 6th, etc. from the right):
  - Multiply each digit by 2
  - If the result is 10 or greater, sum the individual digits (e.g., 14 becomes 1 + 4 = 5)
- Check if the total sum is divisible by 10
- Return `True` if valid, `False` if invalid

### Example:
- **Card number**: `4111-1111-4555-1141`
- **After formatting removal**: `4111111145551141`
- **Result**: `VALID!` (if the Luhn checksum passes)

## Implementation Description

The implementation consists of two main functions:

### 1. **verify_card_number(card_number)**
   This function implements the core Luhn Algorithm validation:

   **Step 1: Process Odd-Positioned Digits**
   - Reverses the card number string using slice notation `[::-1]`
   - Extracts digits at odd positions (0, 2, 4, 6...) using `[::2]`
   - Sums all odd-positioned digits directly

   **Step 2: Process Even-Positioned Digits**
   - Extracts digits at even positions (1, 3, 5, 7...) using `[1::2]`
   - For each even-positioned digit:
     - Multiplies by 2
     - If the result is 10 or greater, applies digit sum reduction:
       - Uses integer division (`//`) to get the tens digit
       - Uses modulo (`%`) to get the ones digit
       - Adds them together (e.g., 14 → 1 + 4 = 5)
   - Sums all processed even-positioned digits

   **Step 3: Validation**
   - Calculates the total sum of odd and even digit sums
   - Prints the total for debugging purposes
   - Returns `True` if `total % 10 == 0`, `False` otherwise

### 2. **main()**
   This function demonstrates the usage:

   - **Input Processing**:
     - Defines a card number with formatting (dashes): `'4111-1111-4555-1141'`
     - Uses `str.maketrans()` to create a translation table that removes dashes and spaces
     - Uses `str.translate()` to remove formatting characters from the card number
   
   - **Validation**:
     - Calls `verify_card_number()` with the cleaned card number
     - Prints `'VALID!'` if the card number passes validation
     - Prints `'INVALID!'` if the card number fails validation

### 3. **Algorithm Details**

   The Luhn Algorithm works as follows:
   
   1. **Reverse the number**: Start from the rightmost digit
   2. **Double every second digit**: Starting from the second digit from the right
   3. **Sum the digits**: If doubling results in a two-digit number, sum the digits
   4. **Add all digits**: Sum all the digits (both processed and unprocessed)
   5. **Check modulo 10**: If the total sum is divisible by 10, the number is valid

   **Example walkthrough** (for `4111111145551141`):
   - Reversed: `1411555411111114`
   - Odd positions (sum directly): 1 + 1 + 5 + 5 + 1 + 1 + 1 + 1 = 16
   - Even positions (double and sum digits): 
     - 4×2=8, 1×2=2, 5×2=10→1+0=1, 4×2=8, 1×2=2, 1×2=2, 1×2=2, 4×2=8
     - Sum: 8+2+1+8+2+2+2+8 = 33
   - Total: 16 + 33 = 49
   - 49 % 10 ≠ 0, so this example would be invalid

### 4. **Key Features**

   - **String Manipulation**: 
     - Uses Python slicing (`[::-1]`, `[::2]`, `[1::2]`) for efficient string operations
     - Uses `str.maketrans()` and `str.translate()` for character removal
   
   - **Numerical Computations**:
     - Integer arithmetic for digit manipulation
     - Modulo operation for validation
     - Integer division and modulo for digit sum reduction
   
   - **Algorithm Implementation**:
     - Correctly implements the Luhn checksum algorithm
     - Handles edge cases (two-digit products)
     - Processes digits in the correct order (right to left)

### 5. **Usage Example**

   ```python
   # Direct usage
   card_number = '4111-1111-4555-1141'
   card_translation = str.maketrans({'-': '', ' ': ''})
   cleaned_number = card_number.translate(card_translation)
   
   if verify_card_number(cleaned_number):
       print('VALID!')
   else:
       print('INVALID!')
   ```

This implementation demonstrates the use of:
- **Variables**: Storing intermediate sums, reversed strings, and processed digits
- **Functions**: Modular design with separate validation and main functions
- **Loops**: Iterating through digits using `for` loops
- **Conditional Statements**: Checking if doubled digits need reduction (`if number >= 10`)
- **String Manipulation**: Slicing, reversing, and translating strings
- **Numerical Computations**: Arithmetic operations, modulo, and integer division
- **Algorithm Implementation**: Step-by-step implementation of a real-world validation algorithm
