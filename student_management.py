# Student Management System

def add_student():
    name = input("Enter student name: ")
    marks1 = int(input("Subject 1 marks: "))
    marks2 = int(input("Subject 2 marks: "))
    marks3 = int(input("Subject 3 marks: "))

    total = marks1 + marks2 + marks3
    percentage = total / 3

    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"

    with open("students.txt", "a") as file:
        file.write(f"{name},{marks1},{marks2},{marks3},{percentage},{grade}\n")

    print("Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as file:
            print("\n--- Student Records ---")
            for line in file:
                print(line)
    except FileNotFoundError:
        print("No records found!")


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")