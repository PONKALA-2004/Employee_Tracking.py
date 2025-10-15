employees = {}

def add_employee():
    emp_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    position = input("Enter Designation: ")
    employees[emp_id] = {"name": name, "position": position}
    print(f"✅ Employee {name} added!")

while True:
    print("\n1. Add Employee\n2. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_employee()
    elif choice == "2":
        break