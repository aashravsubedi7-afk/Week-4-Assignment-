passwords = ["hello", "Hello123", "H3ll0@World", "12345678", "MyP@ss!"]

special = "!@#$%^&*"

for password in passwords:

    print("\nPassword:", password)

    if len(password) < 8:
        print("Missing: At least 8 characters")

    if not any(char.isupper() for char in password):
        print("Missing: Uppercase letter")

    if not any(char.islower() for char in password):
        print("Missing: Lowercase letter")

    if not any(char.isdigit() for char in password):
        print("Missing: Digit")

    if not any(char in special for char in password):
        print("Missing: Special character")

    if (
        len(password) >= 8
        and any(char.isupper() for char in password)
        and any(char.islower() for char in password)
        and any(char.isdigit() for char in password)
        and any(char in special for char in password)
    ):
        print("Strong password")