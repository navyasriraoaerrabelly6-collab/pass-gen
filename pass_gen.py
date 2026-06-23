# ==========================================
# RANDOM PASSWORD GENERATOR
# Project 3 - DecodeLabs
# ==========================================

# Import required modules
import random
import string


# Function to generate password
def generate_password(password_length):

    # Store lowercase letters
    lowercase_letters = string.ascii_lowercase

    # Store uppercase letters
    uppercase_letters = string.ascii_uppercase

    # Store digits
    digits = string.digits

    # Combine all character sets
    all_characters = (
        lowercase_letters +
        uppercase_letters +
        digits
    )

    # Empty password variable
    generated_password = ""

    # Generate password character by character
    for i in range(password_length):

        random_character = random.choice(all_characters)

        generated_password = generated_password + random_character

    return generated_password


# Main Program
print("=" * 50)
print("         RANDOM PASSWORD GENERATOR")
print("=" * 50)

# Get password length from user
password_length = int(
    input("Enter password length: ")
)

# Call function
password = generate_password(password_length)

# Display password
print()
print("Generated Password:", password)
print()
print("Password Generated Successfully!")
print("=" * 50)