🎓 Student Data Organizer

A simple and beginner-friendly Python project for managing student records using basic Python data structures and functions. 🐍

📌 About the Project

Student Data Organizer is a console-based program that allows users to add, view, update, and delete student information.

The project stores student details such as:

•	🆔 Student ID

•	👤 Name

•	🎂 Age

•	📚 Grade

•	📖 Subjects

•	📅 Date of Birth

It also keeps track of all the subjects entered by students.

✨ Features

•	➕ Add new student records

•	📋 Display all student records

•	✏️ Update student information

•	🗑️ Delete student records

•	📚 Display all subjects offered

•	🔍 Search students using Student ID

•	🔁 Menu-based program

•	💾 Stores data while the program is running

•	🌱 Beginner-friendly implementation

🧠 Python Concepts Used

This project demonstrates several important Python concepts:

•	📦 Lists

•	🔢 Sets

•	📖 Dictionaries

•	🔗 Tuples

•	🧩 Functions

•	🔁 for and while loops

•	🔀 if, elif, and else

•	⌨️ User input with input()

•	🔄 String methods such as split() and strip()

•	🗑️ List deletion using del

•	🔍 Searching through lists

•	📝 Updating dictionary values

🗃️ Data Structures Used

📋 List

A list called students stores all student records.

📚 Set

A set called subjects_set stores unique subjects.

This prevents the same subject from being stored multiple times.

📖 Dictionary

Each student is stored as a dictionary containing their personal information, name, age, grade, and subjects.

🔗 Tuple

The student's ID and date of birth are stored together inside a tuple called personal_info.

🛠️ Requirements

🐍 Python 3.x

No external libraries are required.

▶️ How to Run

1.	Install Python 3 if it is not already installed.

2.	Download or clone this repository.

3.	Open the project folder in a terminal.

4.	Run the Python file:

python student_data_organizer.py

Or, on some systems:

python3 student_data_organizer.py

📋 Menu Options

When the program starts, it displays the following menu:

1. Add Student

2. Display Students

3. Update Student

4. Delete Student

5. Display Subjects

6. Exit

➕ Add Student

The program asks for the student's details and adds the record to the student list.

Example:

Enter student details



Student ID: 101

Name: Parva

Age: 18

Grade: A

Enter subjects separated by comma: Python, Maths, Physics

Date of Birth: 15/08/2008



Student added.

📋 Display Students

Displays all the student records currently stored in the program.


✏️ Update Student

The program searches for a student using their Student ID and allows the user to update:

•	Age

•	Grade

•	Subjects

🗑️ Delete Student

The user can enter a Student ID to remove that student's record.

📚 Display Subjects

Displays all unique subjects entered by the students.

🚪 Exit

Selecting option 6 closes the program and displays:

Goodbye!

📂 Project Structure
student_data_organizer/

│

├── student_data_organizer.py

└── README.md

🎯 Learning Goal

The main goal of this project is to understand how lists, sets, dictionaries, tuples, functions, loops, and conditional statements can be combined to create a 
simple data management program.

This project is useful for beginners who are learning how Python data structures work together in a real-world style application. 🚀

🐍 Beginner Python Project
________________________________________
⭐ If you found this project useful for learning Python, consider giving the repository a star!

