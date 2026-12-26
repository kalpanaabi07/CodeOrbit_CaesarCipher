def shift_text(text, key):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - ord("A") + key) % 26 + ord("A"))
        elif ch.islower():
            result += chr((ord(ch) - ord("a") + key) % 26 + ord("a"))
        else:
            result += ch
    return result


def encrypt(text, key):
    return shift_text(text, key)


def decrypt(text, key):
    return shift_text(text, -key)


def get_key():
    while True:
        try:
            return int(input("Enter shift value (key): "))
        except ValueError:
            print("Please enter a valid number.")


def main():
    print("=== Caesar Cipher Tool ===")
    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            text = input("Enter text to encrypt: ")
            key = get_key()
            print("Original  :", text)
            print("Encrypted :", encrypt(text, key))
        elif choice == "2":
            text = input("Enter text to decrypt: ")
            key = get_key()
            print("Encrypted :", text)
            print("Decrypted :", decrypt(text, key))
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
