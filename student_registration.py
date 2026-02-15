import re
from datetime import datetime
import uuid

# ---------------- VALIDATIONS ---------------- #


def validate_name(name):
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    if not re.match(r'^[A-Za-z ]+$', name):
        raise ValueError("Name can only contain letters and spaces.")


def validate_email(email):
    if not email.strip():
        raise ValueError("Email cannot be empty.")
    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        raise ValueError("Invalid email format.")


def validate_dob(dob):
    if not dob.strip():
        raise ValueError("Date of birth cannot be empty.")
    try:
        return datetime.strptime(dob, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Use YYYY-MM-DD.")


# ---------------- EXTRA FEATURES ---------------- #

def calculate_age(dob_date):
    today = datetime.today()
    age = today.year - dob_date.year
    if (today.month, today.day) < (dob_date.month, dob_date.day):
        age -= 1
    return age


def generate_student_id():
    return str(uuid.uuid4())[:8]   # short unique ID


def save_student(student_data):
    with open("students.txt", "a") as file:
        file.write(str(student_data) + "\n")


# ---------------- MAIN PROGRAM ---------------- #

while True:
    print("\n--- Student Registration ---")

    name = input("Enter name: ").strip()
    email = input("Enter email: ").strip()
    dob = input("Enter DOB (YYYY-MM-DD): ").strip()

    try:
        validate_name(name)
        validate_email(email)
        dob_date = validate_dob(dob)

        age = calculate_age(dob_date)
        student_id = generate_student_id()

        student = {
            "ID": student_id,
            "Name": name,
            "Email": email,
            "DOB": dob,
            "Age": age
        }

        save_student(student)

        print("\nStudent registered successfully!")
        print(f"Student ID: {student_id}")
        print(f"Age: {age}")

    except ValueError as e:
        print("Error:", e)

    again = input("\nRegister another student? (yes/no): ").lower()
    if again != "yes":
        print("Program ended.")
        break
