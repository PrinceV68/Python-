# ============================================
# Random Utility Module
# Author : Prince Vaghasiya
# ============================================

import random
import string


# Generate a random number
def random_number():

    start = int(input("Enter Start Range : "))
    end = int(input("Enter End Range : "))

    if start > end:
        return "Start range cannot be greater than End range."

    return random.randint(start, end)


# Generate a list of random numbers
def random_list():

    size = int(input("Enter List Size : "))
    start = int(input("Enter Start Range : "))
    end = int(input("Enter End Range : "))

    if start > end:
        return "Start range cannot be greater than End range."

    numbers = []

    for _ in range(size):
        numbers.append(random.randint(start, end))

    return numbers


# Generate a random password
def random_password():

    print("\n========== PASSWORD GENERATOR ==========")
    print("1. Digits Only")
    print("2. Alphabets Only")
    print("3. Digits + Alphabets")
    print("4. Digits + Alphabets + Symbols")

    choice = int(input("\nEnter Your Choice : "))
    length = int(input("Enter Password Length : "))

    digits = string.digits
    alphabets = string.ascii_letters
    symbols = "!@#$%^&*()_+-=[]{}<>?"

    if choice == 1:
        characters = digits

    elif choice == 2:
        characters = alphabets

    elif choice == 3:
        characters = digits + alphabets

    elif choice == 4:
        characters = digits + alphabets + symbols

    else:
        return "Invalid Choice."

    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


# Generate One-Time Password (OTP)
def generate_otp():

    length = int(input("Enter OTP Length (4-8) : "))

    if length < 4 or length > 8:
        return "OTP length must be between 4 and 8."

    otp = ""

    for _ in range(length):
        otp += random.choice(string.digits)

    return otp