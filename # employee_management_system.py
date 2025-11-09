# employee_management_system.py

class Employee:
    """Simple Employee class for storing details."""
    def __init__(self, emp_id, name, age, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def __str__(self):
        return (f"ID: {self.emp_id}, Name: {self.name}, Age: {self.age}, "
                f"Department: {self.department}, Salary: {self.salary}")

def add_employee(employee_dict):
    while True:
        try:
            emp_id = int(input("Enter Employee ID: "))
        except ValueError:
            print("Invalid ID. Please enter a number.")
            continue

        if emp_id in employee_dict:
            print("Employee ID already exists. Please enter a unique ID.")
        else:
            break

    name = input("Enter Employee Name: ").strip()
    while True:
        try:
            age = int(input("Enter Employee Age: "))
            break
        except ValueError:
            print("Invalid age. Please enter a number.")

    department = input("Enter Employee Department: ").strip()
    while True:
        try:
            salary = float(input("Enter Employee Salary: "))
            break
        except ValueError:
            print("Invalid salary. Please enter a number.")

    employee = Employee(emp_id, name, age, department, salary)
    # Storing as dictionary of dictionaries per your spec
    employee_dict[emp_id] = {
        'name': employee.name,
        'age': employee.age,
        'department': employee.department,
        'salary': employee.salary
    }
    print(f"Employee {employee.name} (ID: {emp_id}) added successfully.\n")

def view_employees(employee_dict):
    if not employee_dict:
        print("No employees available.\n")
        return

    print(f"{'ID':<10}{'Name':<20}{'Age':<10}{'Department':<20}{'Salary':<15}")
    print("-" * 75)
    for emp_id, details in employee_dict.items():
        print(f"{emp_id:<10}{details['name']:<20}{details['age']:<10}"
              f"{details['department']:<20}{details['salary']:<15.2f}")
    print()

def search_employee(employee_dict):
    try:
        emp_id = int(input("Enter Employee ID to search: "))
    except ValueError:
        print("Invalid ID. Please enter a number.\n")
        return

    if emp_id in employee_dict:
        details = employee_dict[emp_id]
        print("Employee found:")
        print(f"Name: {details['name']}")
        print(f"Age: {details['age']}")
        print(f"Department: {details['department']}")
        print(f"Salary: {details['salary']:.2f}\n")
    else:
        print("Employee not found.\n")

def main_menu():
    # Initialize with some sample data
    employees = {
        101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
        102: {'name': 'Anita', 'age': 30, 'department': 'IT', 'salary': 65000}
    }

    while True:
        print("=== Employee Management System ===")
        print("1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ").strip()

        if choice == '1':
            add_employee(employees)
        elif choice == '2':
            view_employees(employees)
        elif choice == '3':
            search_employee(employees)
        elif choice == '4':
            print("Thank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.\n")

if __name__ == "__main__":
    main_menu()
   3