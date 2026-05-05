message = "Secret message 1225".upper()

def encrypt_message(message, shift):
    encrypted_message = ""
    for char in message:
        if char.isalpha():
            shift_amount = shift % 26
            encrypted_char = chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            encrypted_message += encrypted_char
        elif char.isnumeric():
            shift_amount = shift % 10
            encrypted_char = chr((ord(char) - ord('0') + shift_amount) % 10 + ord('0'))
            encrypted_message += encrypted_char
        else:
            encrypted_message += char
    return encrypted_message

def decrypt_message(encrypted_message, shift):
    decrypted_message = ""
    for char in encrypted_message:
        if char.isalpha():
            shift_amount = shift % 26
            decrypted_char = chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
            decrypted_message += decrypted_char
        elif char.isnumeric():
            shift_amount = shift % 10
            decrypted_char = chr((ord(char) - ord('0') - shift_amount) % 10 + ord('0'))
            decrypted_message += decrypted_char
        else:
            decrypted_message += char
    return decrypted_message

while True:
    try:
        shift_value = int(input("Enter the shift value (integer): "))
        break
    except ValueError:
        print("Invalid input. Please enter an integer for the shift value.")
encrypted = encrypt_message(message, shift_value)
decrypted = decrypt_message(encrypted, shift_value)

print("Original message:", message)
print("Encrypted message:", encrypted)
print("Decrypted message:", decrypted)