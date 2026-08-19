# Student Data Organizer

students = []
subjects_set = set()


def add_student():
    print("\nEnter student details")

    student_id = int(input("Student ID: "))
    name = input("Name: ")
    age = int(input("Age: "))
    grade = input("Grade: ")

    subjects = input("Enter subjects separated by comma: ")
    subjects = subjects.split(",")

    for i in range(len(subjects)):
        subjects[i] = subjects[i].strip()

    dob = input("Date of Birth: ")

    personal_info = (student_id, dob)

    for subject in subjects:
        subjects_set.add(subject)

    student = {
        "personal_info": personal_info,
        "name": name,
        "age": age,
        "grade": grade,
        "subjects": subjects
    }

    students.append(student)

    print("Student added.")


def display_students():
    if len(students) == 0:
        print("\nNo students found.")
        return

    print("\nStudent Records")

    for student in students:
        student_id = student["personal_info"][0]
        dob = student["personal_info"][1]

        print("\nStudent ID:", student_id)
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Grade:", student["grade"])
        print("Date of Birth:", dob)
        print("Subjects:", ", ".join(student["subjects"]))


def update_student():
    student_id = int(input("\nEnter Student ID: "))

    for student in students:
        if student["personal_info"][0] == student_id:

            print("1. Update Age")
            print("2. Update Grade")
            print("3. Update Subjects")

            choice = input("Enter choice: ")

            if choice == "1":
                student["age"] = int(input("Enter new age: "))
                print("Age updated.")

            elif choice == "2":
                student["grade"] = input("Enter new grade: ")
                print("Grade updated.")

            elif choice == "3":
                subjects = input("Enter new subjects separated by comma: ")
                subjects = subjects.split(",")

                for i in range(len(subjects)):
                    subjects[i] = subjects[i].strip()

                student["subjects"] = subjects

                for subject in subjects:
                    subjects_set.add(subject)

                print("Subjects updated.")

            else:
                print("Wrong choice.")

            return

    print("Student not found.")


def delete_student():
    student_id = int(input("\nEnter Student ID: "))

    for i in range(len(students)):
        if students[i]["personal_info"][0] == student_id:
            del students[i]
            print("Student deleted.")
            return

    print("Student not found.")


def display_subjects():
    if len(subjects_set) == 0:
        print("\nNo subjects found.")
        return

    print("\nSubjects offered:")

    for subject in subjects_set:
        print(subject)


print("Student Data Organizer")

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display Subjects")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        display_subjects()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")