ALPHABET_SIZE: int = 26


def shift_char(character: str, key: int) -> str:
    if not character.isalpha():
        return character

    if character.isupper():
        first_letter: str = "A"
    else:
        first_letter: str = "a"

    position: int = ord(character) - ord(first_letter)

    shifted_position: int = (position + key) % ALPHABET_SIZE
    shifted_character: str = chr(ord(first_letter) + shifted_position)

    return shifted_character


def encrypt(message: str, key: int) -> str:
    ciphertext: str = ""
    for character in message:
        ciphertext += shift_char(character, key)

    return ciphertext


def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)


if __name__ == "__main__":
    message: str = input("Message: ")
    key: int = int(input("Key: "))

    ciphertext: str = encrypt(message, key)
    print("Ciphertext:", ciphertext)

    plaintext: str = decrypt(ciphertext, key)
    print("Plaintext:", plaintext)

    assert plaintext == message
