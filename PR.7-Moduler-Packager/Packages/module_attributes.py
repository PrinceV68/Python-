# ============================================
# Module Attributes Utility
# Author : Prince Vaghasiya
# ============================================

import math
import random
import datetime
import uuid
import os


# Display attributes of a selected module
def explore_module():

    modules = {
        1: ("Math Module", math),
        2: ("Random Module", random),
        3: ("Datetime Module", datetime),
        4: ("UUID Module", uuid),
        5: ("OS Module", os),
    }

    while True:

        print("\n" + "=" * 50)
        print("        MODULE ATTRIBUTE EXPLORER")
        print("=" * 50)
        print("1. Math Module")
        print("2. Random Module")
        print("3. Datetime Module")
        print("4. UUID Module")
        print("5. OS Module")
        print("6. Back")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 6:
                return "Returning to Main Menu..."

            if choice not in modules:
                print("Invalid Choice. Please try again.")
                continue

            module_name, module = modules[choice]

            print(f"\n========== {module_name.upper()} ==========")
            print(f"Module Name : {module.__name__}")

            if hasattr(module, "__file__"):
                print(f"Module File : {module.__file__}")

            print("\nAvailable Attributes & Functions:\n")

            attributes = dir(module)

            for index, attribute in enumerate(attributes, start=1):
                print(f"{index:>3}. {attribute}")

            print(f"\nTotal Attributes : {len(attributes)}")

        except ValueError:
            print("Please enter a valid numeric input.")