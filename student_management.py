
import csv
import os

FILE_NAME = "students.csv"


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Roll Number", "Name", "Marks"])


# Add student
def add_student():
    roll = input("Enter Roll Number: ")

    students = read_students()

    for student in students:
        if student["Roll Number"] == roll:
            print("Roll Number already exists!")
            return

    name = input("Enter Student Name: ")
    marks = input("Enter Marks: ")

    try:
        mark_value = float(marks)
        if not 0 <= mark_value <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter valid marks.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll, name, marks])

    print("Student added successfully!")


# Read all student records
def read_students():
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


# Display all students
def view_students():
    students = read_students()

    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for student in students:
        print(
            "Roll Number:", student["Roll Number"],
            "| Name:", student["Name"],
            "| Marks:", student["Marks"]
        )


# Search student
def search_student():
    roll = input("Enter Roll Number to search: ")
    students = read_students()

    for student in students:
        if student["Roll Number"] == roll:
            print("\nStudent Found!")
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            return

    print("Student not found!")


# Delete student
def delete_student():
    roll = input("Enter Roll Number to delete: ")
    students = read_students()

    updated_students = [
        student for student in students
        if student["Roll Number"] != roll
    ]

    if len(updated_students) == len(students):
        print("Student not found!")
        return

    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["Roll Number", "Name", "Marks"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(updated_students)

    print("Student deleted successfully!")


# Main program
def main():
    create_file()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Try again.")


main()
