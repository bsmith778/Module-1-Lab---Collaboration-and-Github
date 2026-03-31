# Brittney Smith
# module2_case_study.py
# This program accepts student names and GPAs and determines
# whether the student qualifies for the Dean's List or Honor Roll.

last_name = input("Enter student's last name (or ZZZ to quit): ")

while last_name != "ZZZ":
    first_name = input("Enter student's first name: ")
    gpa = float(input("Enter student's GPA: "))

    if gpa >= 3.5:
        print(first_name, last_name, "has made the Dean's List.")
    elif gpa >= 3.25:
        print(first_name, last_name, "has made the Honor Roll.")
    else:
        print(first_name, last_name, "does not qualify for Dean's List or Honor Roll.")

    last_name = input("Enter student's last name (or ZZZ to quit): ")
    