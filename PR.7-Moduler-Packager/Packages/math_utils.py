# ============================================
# Mathematical Utility Module
# Author : Prince Vaghasiya
# ============================================

import math


# Calculate factorial of a number
def factorial():

    number = int(input("Enter a Number : "))

    if number < 0:
        return "Factorial is not defined for negative numbers."

    result = 1

    for value in range(1, number + 1):
        result *= value

    return result


# Calculate compound interest
def compound_interest():

    principal = float(input("Enter Principal Amount : "))
    rate = float(input("Enter Annual Interest Rate (%) : ")) / 100
    time = float(input("Enter Time (Years) : "))

    amount = principal * math.exp(rate * time)
    interest = amount - principal

    return round(amount, 2), round(interest, 2)


# Calculate trigonometric values
def trigonometry():

    angle = float(input("Enter Angle (Degrees) : "))

    radians = math.radians(angle)

    return (
        round(math.sin(radians), 4),
        round(math.cos(radians), 4),
        round(math.tan(radians), 4),
    )


# Calculate area of different shapes
def area_shapes():

    while True:

        print("\n========== AREA CALCULATOR ==========")
        print("1. Circle")
        print("2. Square")
        print("3. Rectangle")
        print("4. Triangle")
        print("5. Back")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:

                radius = float(input("Enter Radius : "))

                return round(math.pi * radius ** 2, 2)

            elif choice == 2:

                side = float(input("Enter Side : "))

                return round(side ** 2, 2)

            elif choice == 3:

                length = float(input("Enter Length : "))
                width = float(input("Enter Width : "))

                return round(length * width, 2)

            elif choice == 4:

                base = float(input("Enter Base : "))
                height = float(input("Enter Height : "))

                return round(0.5 * base * height, 2)

            elif choice == 5:
                return None

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter valid numeric values.")