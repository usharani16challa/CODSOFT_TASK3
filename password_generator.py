import random
import string

def generate_password(length):
    # Characters to choose from
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly choose characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Take user input
try:
    length = int(input("Enter the desired password length: "))
    if length <= 0:
        print("Please enter a valid positive number.")
    else:
        # Generate and display password
        password = generate_password(length)
        print("Generated Password:", password)
except ValueError:
    print("Please enter a valid number.")