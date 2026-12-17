import json
FILE_NAME = "students.json"
def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            students = json.load(file)
            return students
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Error: JSON file contains invalid data!")
        raise
def create_student():
    # print("Create Function")
    try:
        students = load_students()
    except json.JSONDecodeError:
        return
    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty!")
        return
    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Student name cannot be empty!")
        return
    try:
        student_age = int(input("Enter student age: "))
        student_marks = float(input("Enter student marks: "))
    except ValueError:
        print("Invalid age or marks! Please enter numeric values.")
        return
    if student_age < 0:
        print("Invalid age. Age cannot be negative!")
        return
    if student_marks <0 or student_marks > 100:
        print("Marks must be between 0 and 100!")
        return

    if student_id in students:
        print("Student ID already exists!")
        return
    students[student_id] = {
        "name": student_name,
        "age": student_age,
        "marks": student_marks
    }
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)
    print("Student created successfully!")
# create_student()

def read_students():
    # print("Read Function")
    try:
        students = load_students()
    except json.JSONDecodeError:
        print("Operation cancelled due to invalid JSON!")
        return

    if not students:
        print("No student records found!")
        return
    for student_id, details in students.items():
        print(f"Student ID: {student_id}")
        print(f"Student Name: {details['name']}")
        print(f"Student Age: {details['age']}")
        print(f"Student Marks: {details['marks']}")
        print(".............................")
# read_students()

def update_student():
    # print("Update Function")
    student_id = input("Enter student ID: ").strip()
    try:
        students = load_students()
    except json.JSONDecodeError:
        print("Operation cancelled due to invalid JSON!")
        return
    if student_id in students:
        print("1. update name")
        print("2. update age")
        print("3. update marks")
        choice = input("Enter choice: ")

        if choice == "1":
            student_name = input("Enter student name: ").strip()
            if not student_name:
                print("Student name cannot be empty!")
                return
            students[student_id]["name"] = student_name
        elif choice == "2":
            try:
                student_age = int(input("Enter student age: "))
            except ValueError:
                print("Invalid age! Please enter a number.")
                return
            if student_age < 0:
                print("Age cannot be negative!")
                return
            students[student_id]["age"] = student_age
        elif choice == "3":
            try:
                student_marks = float(input("Enter student marks: "))
            except ValueError:
                print("Invalid marks! Please enter a number.")
                return
            if student_marks < 0 or student_marks > 100:
                print("Marks must be between 0 and 100!")
                return
            students[student_id]["marks"] = student_marks
        else:
            print("Invalid Choice!")
            return
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
        print("Student updated successfully!")

    else:
        print("Student ID does not exist!")
# update_student()
def delete_student():
    # print("Delete Function")
    student_id = input("Enter student ID: ").strip()
    try:
        students = load_students()
    except json.JSONDecodeError:
        print("Operation cancelled due to invalid JSON!")
        return
    if student_id in students:
        del students[student_id]
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
        print("Student deleted successfully!")
    else:
        print("Student ID does not exist!")
# delete_student()
def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Create Student")
        print("2. Read Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            create_student()
        elif choice == "2":
            read_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")
if __name__ == "__main__":
    main()