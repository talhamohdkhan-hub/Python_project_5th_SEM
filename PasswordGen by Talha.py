import random
import string

def generate_password(length=12, use_letters=True, use_numbers=True, use_symbols=True):
    if not (use_letters or use_numbers or use_symbols):
        raise ValueError("At least one character type must be selected.")

    # Character pools
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    # Build allowed character pool
    allowed_chars = ""
    if use_letters:
        allowed_chars += letters
    if use_numbers:
        allowed_chars += numbers
    if use_symbols:
        allowed_chars += symbols

    # Ensure at least one of each chosen type appears in the final password
    password_chars = []
    if use_letters:
        password_chars.append(random.choice(letters))
    if use_numbers:
        password_chars.append(random.choice(numbers))
    if use_symbols:
        password_chars.append(random.choice(symbols))

    # Fill the rest of the password
    remaining_length = length - len(password_chars)
    password_chars += random.choices(allowed_chars, k=remaining_length)

    # Shuffle to avoid predictable placement
    random.shuffle(password_chars)

    return ''.join(password_chars)


# Example usage
if __name__ == "__main__":
    pwd = generate_password(length=16, use_letters=True, use_numbers=True, use_symbols=True)
    print("Generated Password:", pwd)
