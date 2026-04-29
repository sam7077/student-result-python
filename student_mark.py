import json

FILE = "students.json"

# Load data
def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add student
def add_student():
    name = input("Enter name: ")
    marks = []

    for i in range(3):
        m = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)

    total = sum(marks)
    percentage = total / 3

    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage
    }

    data = load_data()
    data.append(student)
    save_data(data)

    print("✅ Student added successfully!")

# View all students
def view_students():
    data = load_data()
    for s in data:
        print(s)

# Find topper
def find_topper():
    data = load_data()
    if not data:
        print("No data")
        return

    topper = max(data, key=lambda x: x["percentage"])
    print("🏆 Topper:", topper["name"], "-", topper["percentage"])

# Search student
def search_student():
    name = input("Enter name to search: ")
    data = load_data()

    for s in data:
        if s["name"].lower() == name.lower():
            print(s)
            return

    print("❌ Not found")

# Menu
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Find Topper")
    print("4. Search Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        search_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")