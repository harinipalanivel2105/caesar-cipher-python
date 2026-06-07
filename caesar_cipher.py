def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = -shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]

    translation_table = str.maketrans(
        alphabet + alphabet.upper(),
        shifted_alphabet + shifted_alphabet.upper()
    )

    return text.translate(translation_table)


def encrypt(text, shift):
    return caesar(text, shift)


def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)


# 🚀 Main Program
if __name__ == "__main__":
    text = input("Enter text: ")
    shift = int(input("Enter shift (1-25): "))

    # Step 1: Encrypt
    encrypted = encrypt(text, shift)
    print("Encrypted:", encrypted)

    # Step 2: Decrypt (IMPORTANT: use encrypted text)
    decrypted = decrypt(encrypted, shift)
    print("Decrypted:", decrypted)