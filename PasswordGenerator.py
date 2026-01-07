# Task 3: Password Generator

import random
import string

def generate_password():
    print("---- PASSWORD GENERATOR ----")

    length = int(input("Enter desired password length: "))

    if length < 4:
        print("Password length should be at least 4 characters.")
        return

    # Character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    all_characters = lowercase + uppercase + digits + symbols

    # Ensure password has at least one character from each set
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill remaining characters
    password += random.choices(all_characters, k=length - 4)

    # Shuffle password characters
    random.shuffle(password)

    print("Generated Password:", "".join(password))


generate_password()
