import secrets
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    # Make sure the password contains all required character types
    password = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    # Fill the remaining positions
    for _ in range(length - 4):
        password.append(secrets.choice(characters))

    # Securely shuffle the password
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


# Ask for password length
length = int(input("Enter password length (minimum 6): "))

if length < 6:
    print("Password length must be at least 6.")
else:
    count = int(input("How many passwords do you want to generate? "))

    print("\nGenerated Passwords:")

    for i in range(count):
        password = generate_password(length)
        print(f"{i + 1}. {password}")