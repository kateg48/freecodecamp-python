# Password Generator with Regular Expressions

## Technical Specification

In this project, you'll learn how to import modules from the Python standard library. You'll also learn how to use Regular Expressions by building your own password generator program.

## Task Description

The task is to implement a secure password generator that creates random passwords meeting specific requirements. The program uses regular expressions to validate that generated passwords meet all specified constraints, ensuring strong and secure passwords.

### Requirements:
- Generate random passwords of configurable length (default: 16 characters)
- Ensure passwords contain at least a specified number of:
  - Numbers (digits)
  - Special characters (punctuation)
  - Uppercase letters
  - Lowercase letters
- Use secure random number generation from the `secrets` module
- Validate password constraints using regular expressions
- Regenerate passwords until all constraints are met
- Provide default values for all parameters

### Example Usage:
- **Default**: Generates a 16-character password with at least 1 of each character type
- **Custom**: Can specify length and minimum counts for each character type
- **Output**: `Generated password: aB3$kL9mN2pQ7rT!`

## Implementation Description

The implementation uses Python standard library modules and regular expressions to create a robust password generator:

### 1. **Module Imports**
   ```python
   import re
   import secrets
   import string
   ```
   - **`re`**: Regular expressions module for pattern matching and validation
   - **`secrets`**: Cryptographically secure random number generator (safer than `random`)
   - **`string`**: String constants for character sets (letters, digits, punctuation)

### 2. **generate_password(length=16, nums=1, special_chars=1, uppercase=1, lowercase=1)**
   This function generates secure passwords meeting specified constraints:

   **Parameters**:
   - `length`: Total length of the password (default: 16)
   - `nums`: Minimum number of digits required (default: 1)
   - `special_chars`: Minimum number of special characters required (default: 1)
   - `uppercase`: Minimum number of uppercase letters required (default: 1)
   - `lowercase`: Minimum number of lowercase letters required (default: 1)

   **Character Set Definition**:
   ```python
   letters = string.ascii_letters  # 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
   digits = string.digits         # '0123456789'
   symbols = string.punctuation   # '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
   all_characters = letters + digits + symbols
   ```
   - Uses `string` module constants for character sets
   - Combines all character types into a single pool
   - Ensures all character types are available for password generation

   **Password Generation Loop**:
   ```python
   while True:
       password = ''
       for _ in range(length):
           password += secrets.choice(all_characters)
   ```
   - Uses an infinite loop to regenerate passwords until constraints are met
   - Generates password character by character using `secrets.choice()`
   - `secrets.choice()` provides cryptographically secure random selection
   - More secure than `random.choice()` for password generation

   **Constraint Definition**:
   ```python
   constraints = [
       (nums, r'\d'),
       (special_chars, fr'[{symbols}]'),
       (uppercase, r'[A-Z]'),
       (lowercase, r'[a-z]')
   ]
   ```
   - Creates a list of tuples: (minimum_count, regex_pattern)
   - **`r'\d'`**: Matches any digit (0-9)
   - **`fr'[{symbols}]'`**: Matches any special character from the symbols string
   - **`r'[A-Z]'`**: Matches any uppercase letter
   - **`r'[a-z]'`**: Matches any lowercase letter
   - Uses f-string with raw string for the symbols pattern

   **Constraint Validation**:
   ```python
   if all(
       constraint <= len(re.findall(pattern, password))
       for constraint, pattern in constraints
   ):
       break
   ```
   - Uses `re.findall()` to find all matches of each pattern in the password
   - `len(re.findall())` counts how many characters match each pattern
   - `all()` checks that all constraints are satisfied
   - Breaks the loop when all constraints are met
   - If constraints aren't met, the loop continues and generates a new password

   **Return**:
   ```python
   return password
   ```
   - Returns the generated password that meets all constraints

### 3. **Main Execution**
   ```python
   if __name__ == '__main__': 
       new_password = generate_password()
       print('Generated password:', new_password)
   ```
   - Uses the `if __name__ == '__main__'` guard for script execution
   - Generates a password with default parameters
   - Prints the generated password

### 4. **Algorithm Details**

   The password generation process works as follows:

   1. **Character Pool Setup**: 
      - Define available characters (letters, digits, symbols)
      - Combine into a single pool

   2. **Generation Loop**:
      - Generate a random password of specified length
      - Use `secrets.choice()` for secure random selection

   3. **Validation**:
      - Use regular expressions to count each character type
      - Check if all minimum requirements are met

   4. **Iteration**:
      - If constraints not met, regenerate password
      - Continue until all constraints are satisfied

   **Example walkthrough** (for default parameters):
   - Generate: `aB3$kL9mN2pQ7rT!`
   - Check digits: `re.findall(r'\d', password)` → `['3', '9', '2', '7']` → 4 digits ≥ 1 ✓
   - Check special: `re.findall(fr'[{symbols}]', password)` → `['$', '!']` → 2 special ≥ 1 ✓
   - Check uppercase: `re.findall(r'[A-Z]', password)` → `['B', 'L', 'N', 'Q', 'T']` → 5 uppercase ≥ 1 ✓
   - Check lowercase: `re.findall(r'[a-z]', password)` → `['a', 'k', 'm', 'p', 'r']` → 5 lowercase ≥ 1 ✓
   - All constraints met → Return password

### 5. **Key Features**

   - **Secure Random Generation**: 
     - Uses `secrets` module instead of `random`
     - Cryptographically secure for password generation
     - Suitable for security-sensitive applications
   
   - **Regular Expression Validation**:
     - Uses `re.findall()` to count character types
     - Pattern matching ensures constraints are met
     - Demonstrates practical use of regex in Python
   
   - **Flexible Configuration**:
     - Configurable password length
     - Adjustable minimum counts for each character type
     - Default values for convenience
   
   - **Guaranteed Constraints**:
     - Regenerates passwords until all requirements are met
     - Ensures strong passwords with required character diversity
   
   - **Standard Library Usage**:
     - Imports from Python standard library
     - No external dependencies required
     - Uses `string` constants for character sets

### 6. **Regular Expression Patterns Explained**

   - **`r'\d'`**: 
     - Raw string (r-prefix) prevents escape sequence interpretation
     - `\d` matches any digit (0-9)
     - Equivalent to `[0-9]`
   
   - **`fr'[{symbols}]'`**: 
     - F-string (f-prefix) allows variable interpolation
     - Raw string (r-prefix) for regex pattern
     - `[{symbols}]` creates a character class with all special characters
     - Escapes special regex characters within the character class
   
   - **`r'[A-Z]'`**: 
     - Character class matching uppercase letters A through Z
     - Matches exactly one uppercase letter per occurrence
   
   - **`r'[a-z]'`**: 
     - Character class matching lowercase letters a through z
     - Matches exactly one lowercase letter per occurrence

### 7. **Usage Examples**

   ```python
   # Default password (16 chars, 1 of each type)
   password1 = generate_password()
   print(password1)  # e.g., 'aB3$kL9mN2pQ7rT!'
   
   # Longer password with more requirements
   password2 = generate_password(length=20, nums=2, special_chars=2)
   print(password2)  # e.g., 'Kp9$mL3#nQ7@rT2!xY5'
   
   # Short password with minimum requirements
   password3 = generate_password(length=8, nums=1, special_chars=1, uppercase=1, lowercase=1)
   print(password3)  # e.g., 'aB3$kL9m'
   
   # Strong password with many special characters
   password4 = generate_password(length=24, special_chars=4, nums=3)
   print(password4)  # e.g., 'aB3$kL9mN2pQ7rT!xY5#zW8@vU4'
   ```

### 8. **Security Considerations**

   - **`secrets` vs `random`**:
     - `secrets` module uses OS-provided random sources
     - Suitable for cryptographic purposes
     - `random` module is not cryptographically secure
   
   - **Password Strength**:
     - Ensures character diversity (numbers, letters, symbols)
     - Configurable length allows for stronger passwords
     - Random selection prevents predictable patterns
   
   - **Constraint Validation**:
     - Guarantees minimum requirements are met
     - Prevents weak passwords with missing character types

### 9. **Why Regular Expressions?**

   Regular expressions provide a powerful and concise way to:
   - **Pattern Matching**: Identify specific character types in strings
   - **Counting**: Count occurrences of patterns efficiently
   - **Validation**: Verify that passwords meet requirements
   - **Flexibility**: Easy to modify patterns for different requirements

This implementation demonstrates the use of:
- **Module Imports**: Importing from Python standard library (`re`, `secrets`, `string`)
- **Variables**: Storing character sets, passwords, and constraints
- **Functions**: Modular function design with default parameters
- **Loops**: `while` loop for regeneration, `for` loop for password generation
- **Conditional Statements**: `if` statement for constraint validation
- **Regular Expressions**: Pattern matching with `re.findall()`
- **String Manipulation**: String concatenation and character selection
- **List Comprehensions**: Generator expression in `all()` function
- **Security**: Using cryptographically secure random number generation
- **Standard Library**: Leveraging built-in Python modules
- **Error Prevention**: Validation ensures password quality
