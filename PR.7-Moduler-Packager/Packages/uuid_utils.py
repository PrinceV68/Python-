# ============================================
# UUID Utility Module
# Author : Prince Vaghasiya
# ============================================

import uuid


# Generate UUID Version 1
def generate_uuid1():

    return uuid.uuid1()


# Generate UUID Version 4
def generate_uuid4():

    return uuid.uuid4()


# Generate UUID based on user choice
def generate_uuid():

    while True:

        print("\n========== UUID GENERATOR ==========")
        print("1. Generate UUID Version 1")
        print("2. Generate UUID Version 4")
        print("3. Back")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                return f"UUID v1 : {generate_uuid1()}"

            elif choice == 2:
                return f"UUID v4 : {generate_uuid4()}"

            elif choice == 3:
                return None

            else:
                print("Invalid Choice. Please try again.")

        except ValueError:
            print("Please enter a valid numeric input.")