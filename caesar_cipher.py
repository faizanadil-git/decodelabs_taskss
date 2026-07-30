"""
Caesar Cipher - Basic Encryption & Decryption
DecodeLabs Industrial Training Kit - Project 2

Implements the classic Caesar cipher:
    Encrypt: E(x) = (x + shift) % 26
    Decrypt: D(x) = (x - shift) % 26

Non-alphabetic characters (spaces, digits, punctuation) pass through unchanged.
"""

UPPER_BASE = ord('A')
LOWER_BASE = ord('a')


def encrypt(text, shift):
    """Encrypt text using a Caesar cipher with the given shift key."""
    result = []
    for char in text:
        if char.isupper():
            result.append(chr((ord(char) - UPPER_BASE + shift) % 26 + UPPER_BASE))
        elif char.islower():
            result.append(chr((ord(char) - LOWER_BASE + shift) % 26 + LOWER_BASE))
        else:
            result.append(char)  # leave spaces, digits, punctuation untouched
    return "".join(result)


def decrypt(text, shift):
    """Decrypt text that was encrypted with the given shift key."""
    return encrypt(text, -shift)


def main():
    print("=== DecodeLabs Caesar Cipher ===")
    while True:
        text = input("\nEnter text to encrypt (or 'q' to quit): ")
        if text.lower() == "q":
            print("Goodbye!")
            break

        try:
            shift = int(input("Enter shift key (integer): "))
        except ValueError:
            print("Shift key must be a whole number. Try again.")
            continue

        encrypted = encrypt(text, shift)
        decrypted = decrypt(encrypted, shift)

        print(f"\nOriginal:  {text}")
        print(f"Encrypted: {encrypted}")
        print(f"Decrypted: {decrypted}")
        print("Match!" if decrypted == text else "Mismatch — check your logic.")


if __name__ == "__main__":
    main()
