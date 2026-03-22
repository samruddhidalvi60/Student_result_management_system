students = []

# -------- FUNCTIONS --------

def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 50:
        return "B"
    elif avg >= 35:
        return "C"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")

    try:
        m1 = float(input("Enter marks 1: "))
        m2 = float(input("Enter marks 2: "))
        m3 = float(input("Enter marks 3: "))
    except:
        print("Invalid input!")
        return

    total = m1 + m2 + m3
    avg = total / 3
    grade = calculate_grade(avg)

    student = {
        "name": name,
        "marks": [m1, m2, m3],
        "total": total,
        "average": avg,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students added")
        return

    print("\n--- Student Records ---")
    for s in students:
        print(f"{s['name']} | Total: {s['total']} | Avg: {s['average']:.2f} | Grade: {s['grade']}")


def find_topper():
    if len(students) == 0:
        print("No students")
        return

    topper = max(students, key=lambda x: x["total"])
    print("\nTopper:")
    print(f"{topper['name']} with {topper['total']} marks")


# -------- MENU --------

while True:
    print("\n==== MENU ====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Find Topper")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        find_topper()
    elif choice == '4':
        print("Exiting program... \nThanks for using our system!")
        break
    else:
        print("Invalid choice")