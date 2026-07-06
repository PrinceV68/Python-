# ============================================
# Multi-Utility Toolkit
# Author : Prince Vaghasiya
# Description : A menu-driven Python application
#               demonstrating Modules & Packages.
# ============================================

from Packages import (
    datetime_utils,
    math_utils,
    random_utils,
    file_utils,
    uuid_utils,
    module_attributes,
)


# ===========================
# Date & Time Menu
# ===========================
def datetime_menu():

    while True:

        print("\n" + "=" * 50)
        print("          DATE & TIME UTILITIES")
        print("=" * 50)
        print("1. Display Current Date & Time")
        print("2. Calculate Date Difference")
        print("3. Format Current Date")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        try:
            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                print(datetime_utils.current_time())

            elif choice == 2:
                print(datetime_utils.get_dates())

            elif choice == 3:
                print(datetime_utils.format_date())

            elif choice == 4:
                print(f"Elapsed Time : {datetime_utils.stop_watch()} seconds")

            elif choice == 5:
                datetime_utils.countdown()

            elif choice == 6:
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid number.")


# ===========================
# Mathematics Menu
# ===========================
def math_menu():

    while True:

        print("\n" + "=" * 50)
        print("          MATHEMATICAL UTILITIES")
        print("=" * 50)
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometric Functions")
        print("4. Area Calculator")
        print("5. Back to Main Menu")

        try:
            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                print(f"Factorial : {math_utils.factorial()}")

            elif choice == 2:

                amount, interest = math_utils.compound_interest()

                print(f"\nFinal Amount      : {amount}")
                print(f"Compound Interest : {interest}")

            elif choice == 3:

                sin, cos, tan = math_utils.trigonometry()

                print(sin)
                print(cos)
                print(tan)

            elif choice == 4:
                print(f"Area : {math_utils.area_shapes()}")

            elif choice == 5:
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid number.")


# ===========================
# Random Utilities Menu
# ===========================
def random_menu():

    while True:

        print("\n" + "=" * 50)
        print("         RANDOM UTILITIES")
        print("=" * 50)
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Generate Password")
        print("4. Generate OTP")
        print("5. Back to Main Menu")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                random_utils.random_number()

            elif choice == 2:
                print(random_utils.random_list())

            elif choice == 3:
                print(random_utils.random_password())

            elif choice == 4:
                print(random_utils.generate_otp())

            elif choice == 5:
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid number.")


# ===========================
# UUID Menu
# ===========================
def uuid_menu():

    while True:

        print("\n" + "=" * 50)
        print("          UUID GENERATOR")
        print("=" * 50)
        print("1. Generate UUID")
        print("2. Back")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                print(uuid_utils.generate_uuid())

            elif choice == 2:
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid number.")


# ===========================
# File Handling Menu
# ===========================
def file_menu():

    while True:

        print("\n" + "=" * 50)
        print("          FILE OPERATIONS")
        print("=" * 50)
        print("1. Create File")
        print("2. Write File")
        print("3. Read File")
        print("4. Append File")
        print("5. Back")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                file_utils.create_file()

            elif choice == 2:
                file_utils.write_entry()

            elif choice == 3:
                file_utils.read_entries()

            elif choice == 4:
                file_utils.append_to_file()

            elif choice == 5:
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid number.")


# ===========================
# Main Program
# ===========================
def main():

    while True:

        print("\n" + "=" * 55)
        print("          MULTI-UTILITY TOOLKIT")
        print("=" * 55)
        print("1. Date & Time Utilities")
        print("2. Mathematical Utilities")
        print("3. Random Utilities")
        print("4. UUID Generator")
        print("5. File Operations")
        print("6. Explore Module Attributes")
        print("7. Exit")

        try:

            choice = int(input("\nEnter Your Choice : "))

            if choice == 1:
                datetime_menu()

            elif choice == 2:
                math_menu()

            elif choice == 3:
                random_menu()

            elif choice == 4:
                uuid_menu()

            elif choice == 5:
                file_menu()

            elif choice == 6:
                print(module_attributes.explore_module())

            elif choice == 7:
                print("\nThank you for using the Multi-Utility Toolkit.")
                break

            else:
                print("Invalid Choice.")

        except ValueError:
            print("Please enter a valid numeric input.")


if __name__ == "__main__":
    main()