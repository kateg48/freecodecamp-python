"""
Unit tests for the Vigenère cipher implementation.
"""

import pytest
from task import VigenereCipher, CipherDirection


class TestCipherDirection:
    """Tests for the CipherDirection enum."""
    
    def test_encrypt_value(self):
        """Test that ENCRYPT has value 1."""
        assert CipherDirection.ENCRYPT == 1
    
    def test_decrypt_value(self):
        """Test that DECRYPT has value -1."""
        assert CipherDirection.DECRYPT == -1


class TestVigenereCipherInitialization:
    """Tests for VigenereCipher initialization and validation."""
    
    def test_default_alphabet(self):
        """Test initialization with default alphabet."""
        cipher = VigenereCipher()
        assert cipher.alphabet == 'abcdefghijklmnopqrstuvwxyz'
    
    def test_custom_alphabet(self):
        """Test initialization with custom alphabet."""
        custom_alphabet = 'abcdefghijklmnopqrstuvwxyz0123456789'
        cipher = VigenereCipher(alphabet=custom_alphabet)
        assert cipher.alphabet == custom_alphabet
    
    def test_empty_alphabet_raises_error(self):
        """Test that empty alphabet raises ValueError."""
        with pytest.raises(ValueError, match="Alphabet cannot be empty"):
            VigenereCipher(alphabet='')
    
    def test_duplicate_characters_in_alphabet_raises_error(self):
        """Test that duplicate characters in alphabet raise ValueError."""
        with pytest.raises(ValueError, match="Alphabet must contain unique characters"):
            VigenereCipher(alphabet='aabbcc')
    
    def test_frozen_dataclass(self):
        """Test that VigenereCipher is immutable."""
        cipher = VigenereCipher()
        with pytest.raises(Exception):  # dataclass.FrozenInstanceError
            cipher.alphabet = 'xyz'


class TestKeyValidation:
    """Tests for key validation."""
    
    def test_empty_key_raises_error(self):
        """Test that empty key raises ValueError."""
        cipher = VigenereCipher()
        with pytest.raises(ValueError, match="Key cannot be empty"):
            cipher.encrypt("message", "")
    
    def test_key_with_invalid_characters_raises_error(self):
        """Test that key with characters not in alphabet raises ValueError."""
        cipher = VigenereCipher()
        with pytest.raises(ValueError, match="Key must contain only characters from the alphabet"):
            cipher.encrypt("message", "key123")
    
    def test_key_with_valid_characters(self):
        """Test that valid key passes validation."""
        cipher = VigenereCipher()
        # Should not raise an error
        result = cipher.encrypt("message", "key")
        assert isinstance(result, str)


class TestEncryption:
    """Tests for encryption functionality."""
    
    def test_simple_encryption(self):
        """Test basic encryption."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello", "key")
        assert result == "rijvs"
    
    def test_encryption_with_uppercase(self):
        """Test encryption preserves case."""
        cipher = VigenereCipher()
        result = cipher.encrypt("Hello", "key")
        assert result == "Rijvs"
    
    def test_encryption_with_mixed_case(self):
        """Test encryption with mixed case message."""
        cipher = VigenereCipher()
        result = cipher.encrypt("HeLLo WoRLd", "key")
        assert result == "RiJVs UoVLd"
    
    def test_encryption_with_special_characters(self):
        """Test encryption preserves non-alphabetic characters."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello, world!", "key")
        assert result == "rijvs, uovld!"
    
    def test_encryption_with_spaces(self):
        """Test encryption preserves spaces."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello world", "key")
        assert result == "rijvs uovld"
    
    def test_encryption_with_long_key(self):
        """Test encryption with key longer than message."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hi", "python")
        assert result == "em"
    
    def test_encryption_with_short_key(self):
        """Test encryption with key shorter than message (key repeats)."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello", "ab")
        # 'h' + 'a' = 'i', 'e' + 'b' = 'f', 'l' + 'a' = 'm', 'l' + 'b' = 'm', 'o' + 'a' = 'p'
        assert result == "ifmmp"
    
    def test_encryption_empty_message(self):
        """Test encryption with empty message."""
        cipher = VigenereCipher()
        result = cipher.encrypt("", "key")
        assert result == ""
    
    def test_encryption_with_numbers(self):
        """Test encryption preserves numbers."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello123", "key")
        assert result == "rijvs123"
    
    def test_encryption_round_trip(self):
        """Test that encryption followed by decryption returns original."""
        cipher = VigenereCipher()
        original = "Hello, World!"
        key = "python"
        encrypted = cipher.encrypt(original, key)
        decrypted = cipher.decrypt(encrypted, key)
        assert decrypted == original


class TestDecryption:
    """Tests for decryption functionality."""
    
    def test_simple_decryption(self):
        """Test basic decryption."""
        cipher = VigenereCipher()
        result = cipher.decrypt("rijvs", "key")
        assert result == "hello"
    
    def test_decryption_with_uppercase(self):
        """Test decryption preserves case."""
        cipher = VigenereCipher()
        result = cipher.decrypt("Rijvs", "key")
        assert result == "Hello"
    
    def test_decryption_with_special_characters(self):
        """Test decryption preserves non-alphabetic characters."""
        cipher = VigenereCipher()
        result = cipher.decrypt("rijvs, uovld!", "key")
        assert result == "hello, world!"
    
    def test_decryption_example_from_main(self):
        """Test decryption with example from main function."""
        cipher = VigenereCipher()
        encrypted_text = 'mrttaqrhknsw ih puggrur'
        cipher_key = 'python'
        result = cipher.decrypt(encrypted_text, cipher_key)
        assert result == 'welcome to freecodecamp'
    
    def test_decryption_empty_message(self):
        """Test decryption with empty message."""
        cipher = VigenereCipher()
        result = cipher.decrypt("", "key")
        assert result == ""


class TestVigenereMethod:
    """Tests for the main vigenere method."""
    
    def test_vigenere_encrypt_direction(self):
        """Test vigenere method with ENCRYPT direction."""
        cipher = VigenereCipher()
        result = cipher.vigenere("hello", "key", CipherDirection.ENCRYPT)
        assert result == "rijvs"
    
    def test_vigenere_decrypt_direction(self):
        """Test vigenere method with DECRYPT direction."""
        cipher = VigenereCipher()
        result = cipher.vigenere("rijvs", "key", CipherDirection.DECRYPT)
        assert result == "hello"
    
    def test_vigenere_default_direction(self):
        """Test vigenere method with default direction (ENCRYPT)."""
        cipher = VigenereCipher()
        result = cipher.vigenere("hello", "key")
        assert result == "rijvs"


class TestCustomAlphabet:
    """Tests with custom alphabets."""
    
    def test_encryption_with_custom_alphabet(self):
        """Test encryption with custom alphabet."""
        custom_alphabet = 'abcdefghijklmnopqrstuvwxyz0123456789'
        cipher = VigenereCipher(alphabet=custom_alphabet)
        result = cipher.encrypt("hello", "test")
        assert isinstance(result, str)
        assert len(result) == len("hello")
    
    def test_decryption_with_custom_alphabet(self):
        """Test decryption with custom alphabet."""
        custom_alphabet = 'abcdefghijklmnopqrstuvwxyz0123456789'
        cipher = VigenereCipher(alphabet=custom_alphabet)
        original = "hello"
        key = "test"
        encrypted = cipher.encrypt(original, key)
        decrypted = cipher.decrypt(encrypted, key)
        assert decrypted == original
    
    def test_uppercase_key_with_custom_alphabet(self):
        """Test that uppercase key works with custom alphabet."""
        custom_alphabet = 'abcdefghijklmnopqrstuvwxyz'
        cipher = VigenereCipher(alphabet=custom_alphabet)
        result = cipher.encrypt("hello", "KEY")
        assert result == "rijvs"


class TestEdgeCases:
    """Tests for edge cases and special scenarios."""
    
    def test_single_character_message(self):
        """Test encryption/decryption with single character."""
        cipher = VigenereCipher()
        result = cipher.encrypt("a", "key")
        assert len(result) == 1
        decrypted = cipher.decrypt(result, "key")
        assert decrypted == "a"
    
    def test_single_character_key(self):
        """Test encryption/decryption with single character key."""
        cipher = VigenereCipher()
        result = cipher.encrypt("hello", "a")
        assert result == "hello"  # 'a' has offset 0, so no change
        decrypted = cipher.decrypt(result, "a")
        assert decrypted == "hello"
    
    def test_key_wraps_around(self):
        """Test that key wraps around for long messages."""
        cipher = VigenereCipher()
        message = "hellohello"  # 10 characters
        key = "ab"  # 2 characters, will wrap 5 times
        result = cipher.encrypt(message, key)
        # First 'h' + 'a', second 'e' + 'b', third 'l' + 'a', etc.
        assert len(result) == len(message)
        decrypted = cipher.decrypt(result, key)
        assert decrypted == message
    
    def test_all_lowercase_alphabet(self):
        """Test that only lowercase characters in alphabet work correctly."""
        cipher = VigenereCipher()
        result = cipher.encrypt("HELLO", "KEY")
        # Should still work because key is converted to lowercase
        assert isinstance(result, str)
        decrypted = cipher.decrypt(result, "KEY")
        assert decrypted == "HELLO"
    
    def test_message_with_only_special_characters(self):
        """Test message containing only special characters."""
        cipher = VigenereCipher()
        result = cipher.encrypt("!@#$%", "key")
        assert result == "!@#$%"
    
    def test_message_with_only_spaces(self):
        """Test message containing only spaces."""
        cipher = VigenereCipher()
        result = cipher.encrypt("   ", "key")
        assert result == "   "
    
    def test_very_long_message(self):
        """Test encryption/decryption with very long message."""
        cipher = VigenereCipher()
        message = "hello" * 100
        key = "key"
        encrypted = cipher.encrypt(message, key)
        decrypted = cipher.decrypt(encrypted, key)
        assert decrypted == message


class TestInternalMethods:
    """Tests for internal helper methods."""
    
    def test_get_key_char_cyclic(self):
        """Test that _get_key_char cycles through key."""
        cipher = VigenereCipher()
        key = "abc"
        assert cipher._get_key_char(key, 0) == 'a'
        assert cipher._get_key_char(key, 1) == 'b'
        assert cipher._get_key_char(key, 2) == 'c'
        assert cipher._get_key_char(key, 3) == 'a'  # Wraps around
        assert cipher._get_key_char(key, 4) == 'b'
    
    def test_transform_char_preserves_case(self):
        """Test that _transform_char preserves case."""
        cipher = VigenereCipher()
        # Lowercase
        result_lower = cipher._transform_char('a', 'b', CipherDirection.ENCRYPT)
        assert result_lower == 'b'
        assert result_lower.islower()
        
        # Uppercase
        result_upper = cipher._transform_char('A', 'b', CipherDirection.ENCRYPT)
        assert result_upper == 'B'
        assert result_upper.isupper()
    
    def test_transform_char_non_alphabetic(self):
        """Test that _transform_char returns non-alphabetic characters unchanged."""
        cipher = VigenereCipher()
        result = cipher._transform_char('!', 'b', CipherDirection.ENCRYPT)
        assert result == '!'
        
        result = cipher._transform_char('1', 'b', CipherDirection.ENCRYPT)
        assert result == '1'
        
        result = cipher._transform_char(' ', 'b', CipherDirection.ENCRYPT)
        assert result == ' '
