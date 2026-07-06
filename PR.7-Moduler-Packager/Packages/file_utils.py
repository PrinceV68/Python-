# ============================================
# File Utility Module
# Author : Prince Vaghasiya
# ============================================

import os


# Create a new text file
def create_file():

    filename = input("Enter File Name : ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    if os.path.exists(filename):
        return f"'{filename}' already exists."

    with open(filename, "w"):
        pass

    return f"'{filename}' created successfully."


# Write content to a file
def write_entry():

    filename = input("Enter File Name : ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    content = input("Enter Content : ")

    try:

        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)

        return "Content written successfully."

    except Exception as error:
        return f"Error : {error}"


# Read content from a file
def read_entries():

    filename = input("Enter File Name : ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    if not os.path.exists(filename):
        return "File does not exist."

    try:

        with open(filename, "r", encoding="utf-8") as file:

            content = file.read()

            if content.strip():
                return content

            return "File is empty."

    except Exception as error:
        return f"Error : {error}"


# Append content to an existing file
def append_to_file():

    filename = input("Enter File Name : ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    content = input("Enter Content to Append : ")

    try:

        with open(filename, "a", encoding="utf-8") as file:
            file.write(content + "\n")

        return "Content appended successfully."

    except Exception as error:
        return f"Error : {error}"


# Delete a file
def delete_file():

    filename = input("Enter File Name : ").strip()

    if not filename.endswith(".txt"):
        filename += ".txt"

    if not os.path.exists(filename):
        return "File does not exist."

    try:

        os.remove(filename)

        return f"'{filename}' deleted successfully."

    except Exception as error:
        return f"Error : {error}"


# Display all text files in the current directory
def list_files():

    files = [file for file in os.listdir() if file.endswith(".txt")]

    if not files:
        return "No text files found."

    return files