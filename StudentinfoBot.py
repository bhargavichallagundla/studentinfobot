students = []

def add_student():
    roll = int(input("Enter the roll number: "))
    name = input("Enter the name: ")
    branch = input("Enter the branch: ")
    marks = input("Enter the 3 subject marks separated by space: ").split()
    marks = list(map(int, marks))
    email = input("Enter the email: ")

    student = {'roll': roll, 'name': name, 'branch': branch, 'marks': marks, 'email': email}
    students.append(student)

    print("Student added successfully!\n")


def display_all():
    if not students:
        print("No student records available.\n")
        return

    for student in students:
        print("-" * 40)
        print(f"Roll no : {student['roll']}")
        print(f"Name : {student['name']}")
        print(f"Branch : {student['branch']}")
        print(f"Marks : {student['marks']}")
        print(f"Email : {student['email']}")
        print(f"Total : {sum(student['marks'])}")
        print(f"Average : {sum(student['marks']) / len(student['marks']):.2f}")
        print()


def search_student():
    rollno = int(input("Enter roll number to search: "))
    for student in students:
        if student['roll'] == rollno:
            print(f"\nStudent found: {student}\n")
            return
    print("Student not found\n")


def update_student():
    rollno = int(input("Enter the roll number to update: "))
    for student in students:
        if student['roll'] == rollno:
            print("What do you want to update?")
            print("1. Name\n2. Branch\n3. Marks\n4. Email")

            choice = input("Enter choice: ")

            if choice == '1':
                student['name'] = input("Enter the new name: ")
            elif choice == '2':
                student['branch'] = input("Enter the new branch: ")
            elif choice == '3':
                marks = input("Enter the 3 new marks: ").split()
                student['marks'] = list(map(int, marks))
            elif choice == '4':
                student['email'] = input("Enter the new email: ")
            else:
                print("Invalid choice!")

            print("Update successful!\n")
            return

    print("Student not found\n")


def delete_student():
    global students
    rollno = int(input("Enter the roll number to delete: "))

    original_length = len(students)
    students = [s for s in students if s['roll'] != rollno]

    if len(students) < original_length:
        print("Student deleted successfully\n")
    else:
        print("Student not found\n")


def filter_by_marks():
    threshold = int(input("Enter marks threshold (total): "))
    print(f"\nStudents scoring above {threshold}:")

    for student in students:
        total = sum(student['marks'])
        if total >= threshold:
            print(f"{student['name']} - Total: {total}")
    print()


def show_topper():
    if not students:
        print("No student records\n")
        return

    topper = max(students, key=lambda s: sum(s['marks']))
    print(f"\nTopper is {topper['name']} with total {sum(topper['marks'])}\n")


def menu():
    while True:
        print("=== Student Info Bot ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by roll number")
        print("4. Update student")
        print("5. Delete student")
        print("6. Filter by total marks")
        print("7. Show topper")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            display_all()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            filter_by_marks()
        elif choice == '7':
            show_topper()
        elif choice == '8':
            print("Exiting --- Thank you!")
            break
        else:
            print("Invalid choice, try again\n")


# Run the program
menu()   
