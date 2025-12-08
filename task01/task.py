"""
This is a module for encrypting and decrypting text using the Vigenère cipher.

The Vigenère cipher is a polyalphabetic encryption method that uses
a sequence of different Caesar ciphers based on the letters of a keyword.
"""

from enum import IntEnum
from typing import Literal
from dataclasses import dataclass


class CipherDirection(IntEnum):
    """Direction of the encryption operation."""
    ENCRYPT = 1
    DECRYPT = -1


@dataclass(frozen=True)
class VigenereCipher:
    """
    Class for working with the Vigenère cipher.
    
    Attributes:
        alphabet: Alphabet for encryption (default is English)
    """
    alphabet: str = 'abcdefghijklmnopqrstuvwxyz'
    
    def __post_init__(self) -> None:
        """Validates the alphabet after initialization."""
        if not self.alphabet:
            raise ValueError("Alphabet cannot be empty")
        if len(self.alphabet) != len(set(self.alphabet)):
            raise ValueError("Alphabet must contain unique characters")
    
    def _validate_key(self, key: str) -> None:
        """
        Validates the key.
        
        Args:
            key: Key for encryption
            
        Raises:
            ValueError: If the key is empty or contains invalid characters
        """
        if not key:
            raise ValueError("Key cannot be empty")
        if not all(char.lower() in self.alphabet for char in key):
            raise ValueError(f"Key must contain only characters from the alphabet: {self.alphabet}")
    
    def _get_key_char(self, key: str, index: int) -> str:
        """
        Gets a key character by index with cyclic repetition.
        
        Args:
            key: Encryption key
            index: Current index
            
        Returns:
            Key character for the current position
        """
        return key[index % len(key)].lower()
    
    def _transform_char(
        self, 
        char: str, 
        key_char: str, 
        direction: CipherDirection
    ) -> str:
        """
        Transforms a single character according to the Vigenère cipher.
        
        Args:
            char: Character to transform
            key_char: Key character
            direction: Transformation direction
            
        Returns:
            Transformed character
        """
        char_lower = char.lower()
        if char_lower not in self.alphabet:
            return char
        
        offset = self.alphabet.index(key_char)
        char_index = self.alphabet.index(char_lower)
        new_index = (char_index + offset * direction) % len(self.alphabet)
        
        # Preserve the case of the original character
        transformed = self.alphabet[new_index]
        return transformed.upper() if char.isupper() else transformed
    
    def vigenere(
        self, 
        message: str, 
        key: str, 
        direction: CipherDirection = CipherDirection.ENCRYPT
    ) -> str:
        """
        Applies the Vigenère cipher to a message.
        
        Args:
            message: Text to encrypt/decrypt
            key: Encryption key
            direction: Operation direction (ENCRYPT or DECRYPT)
            
        Returns:
            Transformed text
            
        Raises:
            ValueError: If the key is invalid
        """
        if not message:
            return message
        
        self._validate_key(key)
        key_lower = key.lower()
        
        result_chars: list[str] = []
        key_index = 0
        
        for char in message:
            if not char.isalpha():
                result_chars.append(char)
            else:
                key_char = self._get_key_char(key_lower, key_index)
                transformed_char = self._transform_char(char, key_char, direction)
                result_chars.append(transformed_char)
                key_index += 1
        
        return ''.join(result_chars)
    
    def encrypt(self, message: str, key: str) -> str:
        """
        Encrypts a message using a key.
        
        Args:
            message: Text to encrypt
            key: Encryption key
            
        Returns:
            Encrypted text
        """
        return self.vigenere(message, key, CipherDirection.ENCRYPT)
    
    def decrypt(self, message: str, key: str) -> str:
        """
        Decrypts a message using a key.
        
        Args:
            message: Text to decrypt
            key: Encryption key
            
        Returns:
            Decrypted text
        """
        return self.vigenere(message, key, CipherDirection.DECRYPT)


def main() -> None:
    """Main function to demonstrate the cipher operation."""
    encrypted_text = 'mrttaqrhknsw ih puggrur'
    cipher_key = 'python'
    
    cipher = VigenereCipher()
    
    print(f'\nEncrypted text: {encrypted_text}')
    print(f'Key: {cipher_key}')
    
    decrypted_text = cipher.decrypt(encrypted_text, cipher_key)
    print(f'\nDecrypted text: {decrypted_text}\n')
    
    # Additional demonstration: encryption and decryption
    original_text = "hello world"
    encrypted = cipher.encrypt(original_text, cipher_key)
    decrypted = cipher.decrypt(encrypted, cipher_key)
    
    print(f'Original text: {original_text}')
    print(f'Encrypted: {encrypted}')
    print(f'Decrypted: {decrypted}')


if __name__ == '__main__':
    main()