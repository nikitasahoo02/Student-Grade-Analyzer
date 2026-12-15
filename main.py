
subjects = [
    "Mathematics",
    "Physics",
    "Chemistry",
    "Computer Science",
    "English"
]


print("=" * 55)
print("          STUDENT GRADE ANALYZER")
print("=" * 55)

student_name = input("Enter student name: ").strip()

while not student_name:
    print("Name cannot be empty.")
    student_name = input("Enter student name: ").strip()

roll_number = input("Enter roll number: ").strip()

while not roll_number:
    print("Roll number cannot be empty.")
    roll_number = input("Enter roll number: ").strip()

marks = {}

print("\nEnter marks for each subject (0-100):")

for subject in subjects:

    while True:
        try:
            mark = float(input(f"Enter marks in {subject}: "))

            if 0 <= mark <= 100:
                marks[subject] = mark
                break

            else:
                print("Invalid marks! Enter a value between 0 and 100.")

        except ValueError:
            print("Please enter a valid numerical value.")


total_marks = sum(marks.values())

number_of_subjects = len(subjects)

maximum_marks = number_of_subjects * 100

average_marks = total_marks / number_of_subjects


highest_subject = max(marks, key=marks.get)

lowest_subject = min(marks, key=marks.get)

highest_mark = marks[highest_subject]

lowest_mark = marks[lowest_subject]


def calculate_grade(average):

    if average >= 90:
        return "A"

    elif average >= 80:
        return "B"

    elif average >= 70:
        return "C"

    elif average >= 60:
        return "D"

    elif average >= 50:
        return "E"

    else:
        return "F"

grade = calculate_grade(average_marks)


def calculate_result(marks):

    for mark in marks.values():

        if mark < 40:
            return "FAIL"

    return "PASS"

result = calculate_result(marks)


def subject_performance(mark):

    if mark >= 90:
        return "Excellent"

    elif mark >= 75:
        return "Very Good"

    elif mark >= 60:
        return "Good"

    elif mark >= 40:
        return "Average"

    else:
        return "Needs Improvement"



def generate_report():

    print("\n")
    print("=" * 55)
    print("              STUDENT PERFORMANCE REPORT")
    print("=" * 55)

    print("Student Name :", student_name)
    print("Roll Number  :", roll_number)

    print("-" * 55)

    print("{:<22} {:<12} {:<20}".format(
        "SUBJECT", "MARKS", "PERFORMANCE"
    ))

    print("-" * 55)

    for subject, mark in marks.items():

        performance = subject_performance(mark)

        print("{:<22} {:<12.2f} {:<20}".format(
            subject, mark, performance
        ))

    print("-" * 55)

    print("Total Marks       :", total_marks, "/", maximum_marks)

    print("Average Marks     :", round(average_marks, 2))

    print("Highest Mark      :", highest_mark, "-", highest_subject)

    print("Lowest Mark       :", lowest_mark, "-", lowest_subject)

    print("Overall Grade     :", grade)

    print("Final Result      :", result)

    print("=" * 55)

    if result == "PASS":
        print("Congratulations! Student has passed.")
    else:
        print("Student has not passed. Improvement required.")

    print("=" * 55)


generate_report()

