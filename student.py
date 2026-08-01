students = []

while True:
    print("\n--- Student Database ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        dept = input("Enter Department: ")

        student = {
            "Roll No": roll,
            "Name": name,
            "Age": age,
            "Department": dept
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            for s in students:
                print(s)

    elif choice == "3":
        roll = input("Enter Roll Number to search: ")
        found = False

        for s in students:
            if s["Roll No"] == roll:
                print("Student Found:")
                print(s)
                found = True
                break

        if not found:
            print("Student not found.")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")