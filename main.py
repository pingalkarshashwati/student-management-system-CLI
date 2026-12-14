
print("================================")
print("STUDENT MANAGEMENT SYSTEM")
print("================================")

print("\n1. Add Student")
print("\n2. View All Students")
print("\n3. Search Student")
print("\n4. Update Student")
print("\n5. Delete Student")
print("\n6. Class Statistics")
print("\n7. Exit")

students = []

choice = int(input("Enter your choice: "))

if choice == 1:
    print("Add Student selected")
    student_name = input("Enter Student Name: ")
    students.append(student_name)
    print("Student added successfully!")

elif choice == 2:
    print("View Students selected")
    if students:
        for student in students:
            print(student)
    else:
        print("No students found.")

elif choice == 3:
    print("Search Student selected")
    search_student = input("Enter Student Name: ")

    stud = False

    for student in students:
        if search_student.lower() == student.lower():
            stud = True
            break

    if stud:
        print("Student found:", search_student)
    else:
        print("Student not found.")

elif choice == 4:
    print("Update Student selected")
    old_name = input("Enter existing Student Name: ")

    if old_name in students:
        new_name = input("Enter new Student Name: ")
        index = students.index(old_name)
        students[index] = new_name
        print("Student updated successfully!")
    else:
        print("Student not found.")

elif choice == 5:
    print("Delete Student selected")
    student_name = input("Enter Student Name: ")

    if student_name in students:
        students.remove(student_name)
        print("Student deleted successfully!")
    else:
        print("Student not found.")

elif choice == 6:
    print("Class Statistics selected")
    print("Total Students:", len(students))

elif choice == 7:
    print("Exiting program...")

else:
    print("Invalid Choice")
