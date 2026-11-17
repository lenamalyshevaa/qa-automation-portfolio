#все случаи для пароля одним parametrize, минимум 8 строк. 
# Обязательно граничные: 7, 8, 20 и 21 символ. 
# Каждой строке дай понятный id, чтобы в выводе было видно, какой случай упал (нагугли параметр ids).

from validate_password import is_valid_password
import pytest


# uppercase and digits
# digits 
# digits and lowercase 
# uppercase
# lowercase 
# empty

@pytest.mark.parametrize("pwd, expected",[
    ("123456A", False),  # 7 символов есть цифра и заглавная буква
    ("1234567A", True),   # 8 символов верный есть цифра и заглавная буква
    ("1234567890123456789A", True),  # 20 символов есть цифра и заглавная буква
    ("12345678901234567890A", False),  # 21 символ есть цифра и заглавная буква


    ("12345678", False),  # только цифры
    ("1234567a", False),   # 8 символов цифры и строчная буква
    ('ABCDEFGH', False),  # 8 символов, только заглавные буквы
    ('abcdefgh', False),  # 8 символов, только строчные буквы
    ('', False)  # пустая строка

], ids=["7_chars_has_digit_and_uppercase", "8_chars_has_digit_and_uppercase", "20_chars_has_digit_and_uppercase", "21_chars_has_digit_and_uppercase", 
        "has_only_digit", "has_digit_and_lowercase", "has_only_uppercase", "has_only_lowercase", "empty_string"])

def test_is_valid_password(pwd, expected):
    assert is_valid_password(pwd) == expected
