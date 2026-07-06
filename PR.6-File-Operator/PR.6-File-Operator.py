# ============================================
# Personal Journal Manager
# Author : Prince Vaghasiya
# ============================================

import os
from datetime import datetime


# Function to add a new journal entry
def add_entry(filename):

    entry = input("\nEnter your journal entry:\n")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(filename, "a") as file:
        file.write(f"[{timestamp}]\n")
        file.write(entry + "\n\n")

    print("\nEntry added successfully.")


# Function to display all journal entries
def view_entries(filename):

    if not os.path.exists(filename):
        print("\nNo journal entries found.")
        return

    print("\n========== JOURNAL ENTRIES ==========\n")

    with open(filename, "r") as file:
        print(file.read())


# Function to search journal entries
def search_entry(filename):

    if not os.path.exists(filename):
        print("\nJournal file does not exist.")
        return

    keyword = input("\nEnter keyword to search: ")

    found = False

    with open(filename, "r") as file:

        for line in file:

            if keyword.lower() in line.lower():
                print(line.strip())
                found = True

    if not found:
        print("\nNo matching entries found.")


# Function to delete all entries
def delete_entries(filename):

    if os.path.exists(filename):
        os.remove(filename)
        print("\nAll journal entries deleted successfully.")

    else:
        print("\nJournal is already empty.")


# ===========================
# Main Program
# ===========================

filename = input("Enter journal file name (with .txt extension): ")

while True:

    print("\n======================================")
    print("      PERSONAL JOURNAL MANAGER")
    print("======================================")

    print("1. Add New Entry")
    print("2. View All Entries")
    print("3. Search Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    try:

        choice = int(input("\nEnter Your Choice: "))

        # Add Entry
        if choice == 1:
            add_entry(filename)

        # View Entries
        elif choice == 2:
            view_entries(filename)

        # Search Entry
        elif choice == 3:
            search_entry(filename)

        # Delete Entries
        elif choice == 4:
            delete_entries(filename)

        # Exit Program
        elif choice == 5:
            print("\nThank you for using Personal Journal Manager.")
            break

        else:
            print("Invalid choice. Please select between 1 and 5.")

    except ValueError:
        print("Please enter a valid numeric value.")