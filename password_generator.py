import random
import string

def generate_password(length, use_symbols):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    characters = letters + digits

    if use_symbols:
        characters += symbols

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def save_password(password):
    with open("passwords.txt", "a") as file:
        file.write(password + "\n")


def main():
    print("🔐 Random Password Generator")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    symbol_choice = input("Include symbols? (y/n): ").lower()
    use_symbols = symbol_choice == 'y'

    password = generate_password(length, use_symbols)

    print(f"\n✅ Generated Password: {password}")

    save_choice = input("Save password to file? (y/n): ").lower()

    if save_choice == 'y':
        save_password(password)
        print("💾 Password saved to passwords.txt")


if __name__ == "__main__":
    main()