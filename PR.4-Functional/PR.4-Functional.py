# ============================================
# Data Analyzer & Transformer Program
# Author  : Prince Vaghasiya
# ============================================

# Function to input data
def input_data():
    data = []

    rows = int(input("Enter number of arrays: "))

    for i in range(rows):
        values = list(map(int, input(f"Enter values for Array {i + 1}: ").split()))
        data.extend(values)

    print("\nData stored successfully!\n")
    return data


# Function to display stored data
def display_data(data):

    if not data:
        print("\nNo data available.")
        return

    print("\n========== STORED DATA ==========")

    for i, value in enumerate(data, start=1):
        print(f"{i}. {value}")


# Function to display summary using built-in functions
def display_summary(data):

    if not data:
        print("\nNo data available.")
        return

    print("\n========== DATA SUMMARY ==========")
    print(f"Total Elements : {len(data)}")
    print(f"Minimum Value  : {min(data)}")
    print(f"Maximum Value  : {max(data)}")
    print(f"Total Sum      : {sum(data)}")


# Recursive function to calculate factorial
def factorial(num):

    if num == 0 or num == 1:
        return 1

    return num * factorial(num - 1)


# Function to filter data using lambda function
def filter_data(data):

    if not data:
        print("\nNo data available.")
        return

    threshold = int(input("Enter Threshold Value : "))

    filtered = list(filter(lambda x: x >= threshold, data))

    print("\nFiltered Data :", filtered)


# Function to sort data
def sort_data(data):

    if not data:
        print("\nNo data available.")
        return

    print("\n1. Ascending")
    print("2. Descending")

    choice = int(input("Enter Choice : "))

    if choice == 1:
        print("\nAscending Order")
        print(sorted(data))

    elif choice == 2:
        print("\nDescending Order")
        print(sorted(data, reverse=True))

    else:
        print("Invalid Choice.")


# Function that returns multiple values
def dataset_statistics(data):

    if not data:
        return None

    minimum = min(data)
    maximum = max(data)
    total = sum(data)
    average = total / len(data)

    return minimum, maximum, total, average


# ===========================
# Main Program
# ===========================

dataset = []

while True:

    print("\n========================================")
    print(" DATA ANALYZER & TRANSFORMER PROGRAM")
    print("========================================")
    print("1. Input Data")
    print("2. Display Data")
    print("3. Display Summary (Built-in Functions)")
    print("4. Calculate Factorial (Recursion)")
    print("5. Filter Data (Lambda Function)")
    print("6. Sort Data")
    print("7. Dataset Statistics (Return Multiple Values)")
    print("8. Exit")

    try:

        choice = int(input("\nEnter Your Choice : "))

        # Input Data
        if choice == 1:
            dataset = input_data()

        # Display Stored Data
        elif choice == 2:
            display_data(dataset)

        # Display Summary
        elif choice == 3:
            display_summary(dataset)

        # Factorial using Recursion
        elif choice == 4:

            number = int(input("Enter Number : "))

            if number < 0:
                print("Factorial does not exist for negative numbers.")

            else:
                print(f"Factorial of {number} = {factorial(number)}")

        # Filter Data
        elif choice == 5:
            filter_data(dataset)

        # Sort Data
        elif choice == 6:
            sort_data(dataset)

        # Dataset Statistics
        elif choice == 7:

            result = dataset_statistics(dataset)

            if result:

                minimum, maximum, total, average = result

                print("\n========== DATASET STATISTICS ==========")
                print(f"Minimum Value : {minimum}")
                print(f"Maximum Value : {maximum}")
                print(f"Total Sum     : {total}")
                print(f"Average Value : {average:.2f}")

            else:
                print("No data available.")

        # Exit Program
        elif choice == 8:
            print("\nThank You For Using Data Analyzer & Transformer Program.")
            break

        else:
            print("Invalid Choice. Please try again.")

    except ValueError:
        print("Please enter valid numeric input.")