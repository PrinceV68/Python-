# ============================================
# OOP Wrapper Management System
# Author : Prince Vaghasiya
# ============================================

# Base Class
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_details(self):
        return f"Name : {self.name}\nAge  : {self.age}"


# Derived Class
class Employee(Person):

    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def get_details(self):
        return (
            f"{super().get_details()}\n"
            f"Employee ID : {self.employee_id}\n"
            f"Salary      : ₹{self.salary}"
        )


# Multilevel Derived Class
class Manager(Employee):

    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def get_details(self):
        return (
            f"{super().get_details()}\n"
            f"Department  : {self.department}"
        )


# Lists to store objects
people = []
employees = []
managers = []


# Function to create Person
def create_person():

    name = input("Enter Name : ")
    age = input("Enter Age : ")

    person = Person(name, age)
    people.append(person)

    print("\nPerson created successfully.")


# Function to create Employee
def create_employee():

    name = input("Enter Name : ")
    age = input("Enter Age : ")
    employee_id = input("Enter Employee ID : ")
    salary = input("Enter Salary : ")

    employee = Employee(name, age, employee_id, salary)
    employees.append(employee)

    print("\nEmployee created successfully.")


# Function to create Manager
def create_manager():

    name = input("Enter Name : ")
    age = input("Enter Age : ")
    employee_id = input("Enter Employee ID : ")
    salary = input("Enter Salary : ")
    department = input("Enter Department : ")

    manager = Manager(name, age, employee_id, salary, department)
    managers.append(manager)

    print("\nManager created successfully.")


# Function to display object details
def show_details():

    print("\n========== SHOW DETAILS ==========")
    print("1. Person Details")
    print("2. Employee Details")
    print("3. Manager Details")

    try:

        choice = int(input("\nEnter Choice : "))

        if choice == 1:

            print("\n----- Person Details -----")

            if not people:
                print("No Person records available.")

            else:
                for person in people:
                    print(person.get_details())
                    print("-" * 30)

        elif choice == 2:

            print("\n----- Employee Details -----")

            if not employees:
                print("No Employee records available.")

            else:
                for employee in employees:
                    print(employee.get_details())
                    print("-" * 30)

        elif choice == 3:

            print("\n----- Manager Details -----")

            if not managers:
                print("No Manager records available.")

            else:
                for manager in managers:
                    print(manager.get_details())
                    print("-" * 30)

        else:
            print("Invalid Choice.")

    except ValueError:
        print("Please enter a valid number.")


# ==========================
# Main Program
# ==========================

while True:

    print("\n======================================")
    print("      OOP WRAPPER MANAGEMENT SYSTEM")
    print("======================================")

    print("1. Create Person")
    print("2. Create Employee")
    print("3. Create Manager")
    print("4. Show Details")
    print("5. Exit")

    try:

        choice = int(input("\nEnter Your Choice : "))

        if choice == 1:
            create_person()

        elif choice == 2:
            create_employee()

        elif choice == 3:
            create_manager()

        elif choice == 4:
            show_details()

        elif choice == 5:
            print("\nThank you for using the OOP Wrapper Management System.")
            break

        else:
            print("Invalid Choice.")

    except ValueError:
        print("Please enter a valid numeric input.")
        