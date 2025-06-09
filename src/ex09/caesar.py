#!/usr/bin/env python3
import sys

class CaesarCipher:
    def __init__(self):
        # Алфавит для шифрования (только латинские буквы)
        self.alphabet = 'abcdefghijklmnopqrstuvwxyz'
        self.upper_alphabet = self.alphabet.upper()
    
    def check_language(self, text):
        """Проверяет, содержит ли текст не-латинские символы"""
        for char in text:
            if char.isalpha() and char not in self.alphabet and char not in self.upper_alphabet:
                raise ValueError("На английском пожалуйста")
    
    def shift_char(self, char, shift, operation):
        """Сдвигает символ на указанное количество позиций"""
        if char in self.alphabet:
            alphabet = self.alphabet
        elif char in self.upper_alphabet:
            alphabet = self.upper_alphabet
        else:
            return char  # Не буква - возвращаем как есть
        
        index = alphabet.index(char)
        if operation == 'encode':
            new_index = (index + shift) % 26
        else:  # decode
            new_index = (index - shift) % 26
        return alphabet[new_index]
    
    def process_text(self, text, shift, operation):
        """Обрабатывает текст - шифрует или дешифрует"""
        self.check_language(text)
        result = []
        for char in text:
            result.append(self.shift_char(char, shift, operation))
        return ''.join(result)

def main():
    if len(sys.argv) != 4:
        raise ValueError("Формат ввода: python3 caesar.py (encode или decode) 'text' shift")
    
    operation = sys.argv[1]
    text = sys.argv[2]
    try:
        shift = int(sys.argv[3])
    except ValueError:
        raise ValueError("Должно быть целое число")
    
    if operation not in ['encode', 'decode']:
        raise ValueError("Должен вводить 'encode' или 'decode'")
    
    cipher = CaesarCipher()
    try:
        result = cipher.process_text(text, shift, operation)
        print(result)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
