# student_record.py

# Function to add a student record to the file
def add_student(name, age, major):
    with open("students.txt", "a") as file:
        file.write(f"{name},{age},{major}\n")
    print(f"Student '{name}' added successfully!")

# Function to view all student records from the file
def view_students():
    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("No student records found.")
                return
            
            print("\nStudent Records")
            print("-" * 30)
            for line in lines:
                name, age, major = line.strip().split(",")
                print(f"Name: {name}")
                print(f"Age: {age}")
                print(f"Major: {major}\n")
    except FileNotFoundError:
        print("No student records file found. Please add a student first.")

# --- Main Program ---

# Add at least 5 students
add_student("Alice", 20, "Computer Science")
add_student("Bob", 21, "Mechanical Engineering")
add_student("Charlie", 19, "Electrical Engineering")
add
