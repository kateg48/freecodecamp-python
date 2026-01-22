# Vigenère Cipher Implementation

## Technical Specification

This project focuses on fundamental programming concepts in Python, such as variables, functions, loops, and conditional statements. You'll use these to code your first programs.

## Task Description

The task is to implement a Vigenère cipher - a method of encrypting alphabetic text using a simple form of polyalphabetic substitution. The Vigenère cipher uses a keyword to shift letters in the plaintext, making it more secure than a simple Caesar cipher.

### Requirements:
- Implement a cipher class that can encrypt and decrypt text messages
- Support case preservation (uppercase letters remain uppercase, lowercase remain lowercase)
- Handle non-alphabetic characters (spaces, punctuation) without modification
- Validate the encryption key to ensure it contains only valid alphabet characters
- Provide both encryption and decryption functionality
- Use a configurable alphabet (default: English lowercase letters)

### Example:
- **Encrypted text**: `mrttaqrhknsw ih puggrur`
- **Key**: `python`
- **Decrypted text**: `welcome to freecodecamp`

## Implementation Description

The implementation consists of the following components:

### 1. **CipherDirection Enum**
   - An `IntEnum` that defines the direction of the cipher operation
   - `ENCRYPT = 1` for encryption
   - `DECRYPT = -1` for decryption

### 2. **VigenereCipher Class**
   A dataclass-based implementation with the following features:

   - **Alphabet Configuration**: Defaults to English lowercase alphabet (`abcdefghijklmnopqrstuvwxyz`), but can be customized
   
   - **Validation Methods**:
     - `__post_init__()`: Validates that the alphabet is non-empty and contains unique characters
     - `_validate_key()`: Ensures the key is non-empty and contains only characters from the alphabet
   
   - **Core Methods**:
     - `_get_key_char()`: Retrieves a key character at a given index with cyclic repetition (wraps around when the key is shorter than the message)
     - `_transform_char()`: Transforms a single character using the Vigenère cipher algorithm, preserving the original case
     - `vigenere()`: Main method that applies the cipher transformation to an entire message
     - `encrypt()`: Convenience method for encryption
     - `decrypt()`: Convenience method for decryption

### 3. **Algorithm Details**

   The Vigenère cipher works by:
   1. Repeating the key cyclically to match the length of the message
   2. For each alphabetic character in the message:
      - Finding the position of the corresponding key character in the alphabet
      - Shifting the message character by that position (forward for encryption, backward for decryption)
      - Wrapping around using modulo arithmetic
      - Preserving the original case of the character
   3. Non-alphabetic characters (spaces, punctuation, etc.) are left unchanged

### 4. **Key Features**

   - **Case Preservation**: Uppercase and lowercase letters maintain their original case
   - **Non-alphabetic Handling**: Spaces, punctuation, and other non-alphabetic characters pass through unchanged
   - **Input Validation**: Comprehensive validation of both the alphabet and encryption key
   - **Modular Design**: Clean separation of concerns with private helper methods
   - **Type Hints**: Full type annotations for better code clarity and IDE support

### 5. **Usage Example**

   ```python
   cipher = VigenereCipher()
   
   # Encryption
   encrypted = cipher.encrypt("hello world", "python")
   
   # Decryption
   decrypted = cipher.decrypt(encrypted, "python")
   ```

This implementation demonstrates the use of:
- **Variables**: Storing alphabet, keys, and intermediate values
- **Functions**: Modular methods for different operations
- **Loops**: Iterating through message characters
- **Conditional Statements**: Validating input, checking character types, and determining transformations
- **Classes and Data Structures**: Object-oriented design with dataclasses and enums
- **Error Handling**: Input validation with meaningful error messages

