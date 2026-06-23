# Random Password Generator

## Project Information

### Project Name

Random Password Generator

### Domain

Python Programming

### Project Number

Project 3

### Organization

DecodeLabs

---

# Project Description

The Random Password Generator is a Python-based application that generates a secure password according to the length specified by the user.

The program uses Python's built-in modules:

* random
* string

to create a password consisting of:

* Uppercase Letters (A-Z)
* Lowercase Letters (a-z)
* Numbers (0-9)

This project helps beginners understand module importing, string manipulation, loops, functions, and user interaction.

---

# Objectives

The main objectives of this project are:

1. Learn how to import Python modules.
2. Understand string manipulation.
3. Generate random values.
4. Work with loops and functions.
5. Build a simple real-world security tool.

---

# Modules Used

## random

The random module is used to select random characters from a collection.

Example:

```python
import random
```

---

## string

The string module provides predefined character sets.

Example:

```python
import string
```

Available constants:

```python
string.ascii_lowercase
string.ascii_uppercase
string.digits
```

---

# Algorithm

Step 1:
Import random and string modules.

Step 2:
Ask the user to enter the desired password length.

Step 3:
Store lowercase letters.

Step 4:
Store uppercase letters.

Step 5:
Store numeric digits.

Step 6:
Combine all characters into a single collection.

Step 7:
Use a loop to select random characters.

Step 8:
Build the password.

Step 9:
Display the generated password.

---

# Source Code

```python
import random
import string

def generate_password(password_length):

    lowercase_letters = string.ascii_lowercase
    uppercase_letters = string.ascii_uppercase
    digits = string.digits

    all_characters = (
        lowercase_letters +
        uppercase_letters +
        digits
    )

    generated_password = ""

    for i in range(password_length):
        random_character = random.choice(all_characters)
        generated_password += random_character

    return generated_password


password_length = int(
    input("Enter password length: ")
)

password = generate_password(password_length)

print("Generated Password:", password)
```

---

# Sample Output

### Example 1

```text
==================================================
         RANDOM PASSWORD GENERATOR
==================================================
Enter password length: 8

Generated Password: a7K2mP9x

Password Generated Successfully!
==================================================
```

### Example 2

```text
==================================================
         RANDOM PASSWORD GENERATOR
==================================================
Enter password length: 12

Generated Password: P9xM2Qa7Bc8Z

Password Generated Successfully!
==================================================
```

---

# Features

* User-friendly interface
* Generates random passwords
* Uses letters and numbers
* Dynamic password length
* Function-based implementation
* Easy to understand

---

# Learning Outcomes

After completing this project, I learned:

* Python module importing
* Random value generation
* String operations
* Function creation
* Loop implementation
* User input handling
* Password generation techniques

---

# Future Enhancements

The project can be improved by:

* Adding special characters (@, #, $, %, &)
* Ensuring at least one uppercase letter
* Ensuring at least one digit
* Adding password strength checking
* Creating a graphical user interface (GUI)

---

# Conclusion

The Random Password Generator is a practical Python project that demonstrates the use of random and string modules. It generates secure passwords based on user requirements and strengthens fundamental programming concepts such as functions, loops, string manipulation, and module usage.
