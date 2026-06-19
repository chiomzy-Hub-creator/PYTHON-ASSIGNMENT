"""
Exercise 1 -- Your Name, Your Cipher
INSTRUCTOR REFERENCE SOLUTION (placeholder data -- for grading/answer-key use only)
"""

full_name = "Arukwe Ruth Chioma"
first_name = full_name.split()[0]
shift = len(first_name)


def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


print("Original name :", full_name)
print("First name    :", first_name, f"(shift = {shift})")

encrypted = encrypt(full_name, shift)
print("Encrypted     :", encrypted)

decrypted = decrypt(encrypted, shift)
print("Decrypted     :", decrypted)