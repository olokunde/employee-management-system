import csv
import os

file_name = "employees.csv"

def create_file_if_not_exists():
    if not os.path.isfile(file_name):
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Employee ID", "Name", "Department", "Position", "Salary"])


def add_employee():
    employee_id = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    department = input("Enter Department: ")
    position = input("Enter Position: ")
    salary = input("Enter Salary: ")

    create_file_if_not_exists()

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([employee_id, name, department, position, salary])

    print("Employee added successfully.")


def view_employees():
    create_file_if_not_exists()

    with open(file_name, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(row)


def search_employee():
    create_file_if_not_exists()

    search_id = input("Enter Employee ID to search: ")
    found = False

    with open(file_name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Employee ID"] == search_id:
                print("\nEmployee Found:")
                print(f"ID: {row['Employee ID']}")
                print(f"Name: {row['Name']}")
                print(f"Department: {row['Department']}")
                print(f"Position: {row['Position']}")
                print(f"Salary: {row['Salary']}")
                found = True
                break

    if not found:
        print("Employee not found.")


def update_employee():
    create_file_if_not_exists()

    search_id = input("Enter Employee ID to update: ")
    employees = []
    found = False

    with open(file_name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Employee ID"] == search_id:
                print("Leave blank if you do not want to change a field.")

                new_name = input(f"Enter new name ({row['Name']}): ")
                new_department = input(f"Enter new department ({row['Department']}): ")
                new_position = input(f"Enter new position ({row['Position']}): ")
                new_salary = input(f"Enter new salary ({row['Salary']}): ")

                if new_name:
                    row["Name"] = new_name
                if new_department:
                    row["Department"] = new_department
                if new_position:
                    row["Position"] = new_position
                if new_salary:
                    row["Salary"] = new_salary

                found = True

            employees.append(row)

    with open(file_name, "w", newline="") as file:
        fieldnames = ["Employee ID", "Name", "Department", "Position", "Salary"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)

    if found:
        print("Employee updated successfully.")
    else:
        print("Employee not found.")


def delete_employee():
    create_file_if_not_exists()

    search_id = input("Enter Employee ID to delete: ")
    employees = []
    found = False

    with open(file_name, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Employee ID"] != search_id:
                employees.append(row)
            else:
                found = True

    with open(file_name, "w", newline="") as file:
        fieldnames = ["Employee ID", "Name", "Department", "Position", "Salary"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)

    if found:
        print("Employee deleted successfully.")
    else:
        print("Employee not found.")


def main():
    while True:
        print("\nEmployee Management System")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Delete Employee")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


main()