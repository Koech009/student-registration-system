import re
from datetime import datetime


def validate_name(name):
    if not name:
        raise ValueError("name cannot be empty")
    if not re.match(r'^[A-Za-z ]+$', name):
        raise ValueError("Name can only contain letters and spaces.")


def validate_email(email):
    if not email:
        raise ValueError("Email cannot be empty.")
    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        raise ValueError("Invalid email format.")


def validate_dob(dob):
    if not dob:
        raise ValueError("Date of birth cannot be empty.")
    try:
        datetime.strptime(dob, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")


# Student registration
name = input("Enter your name: ")
email = input("Enter your email address: ")
dob = input("Enter your date of birth (YYYY-MM-DD): ")

try:
    validate_name(name)
    validate_email(email)
    validate_dob(dob)

    # If all validations pass print
    print("Student registration successful!")

except ValueError as e:
    print(f"Error: {str(e)}")
