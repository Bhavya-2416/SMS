import csv
from pathlib import Path

SUBJECTS = (
    "Python",
    "Mathematics",
    "English",
    "Physics",
    "Data Analytics",
)

STUDENT_DATA = []

students = {}


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(SUBJECTS)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    return "F"


def get_result(marks):
    return "PASS" if all(mark >= 40 for mark in marks) else "FAIL"


def get_student_summary(student):
    marks = student["marks"]
    average = calculate_average(marks)
    return {
        "total": calculate_total(marks),
        "average": average,
        "grade": calculate_grade(average),
        "result": get_result(marks),
        "highest": max(marks),
        "lowest": min(marks),
    }


def input_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def input_name(prompt="Enter student name: "):
    while True:
        name = input(prompt).strip()
        if not name:
            print("Name cannot be empty.")
        elif not any(character.isalpha() for character in name):
            print("Name cannot contain only numbers.")
        else:
            return name


def input_number(prompt, minimum, maximum, number_type=float):
    while True:
        raw_value = input(prompt).strip()
        try:
            value = number_type(raw_value)
            if minimum <= value <= maximum:
                return value
            print(f"Enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def input_marks(subject):
    return input_number(f"Enter {subject} marks (0-100): ", 0, 100, float)


def get_student(roll_no):
    return students.get(roll_no)


def print_student_result(roll_no):
    student = get_student(roll_no)
    if student is None:
        print("Student record not found.")
        return

    summary = get_student_summary(student)
    print("\n========== STUDENT RESULT ==========")
    print(f"Roll Number : {roll_no}")
    print(f"Name        : {student['name']}")
    print("\nSubject-wise Marks:")
    for subject, mark in zip(SUBJECTS, student["marks"]):
        print(f"{subject:<18}: {mark:g}")

    print("------------------------------------")
    print(f"Total Marks : {summary['total']:g} / 500")
    print(f"Average     : {summary['average']:.2f}")
    print(f"Highest     : {summary['highest']:g}")
    print(f"Lowest      : {summary['lowest']:g}")
    print(f"Grade       : {summary['grade']}")
    print(f"Academic Result : {summary['result']}")
    print(f"Attendance  : {student['attendance']:g}%")
    eligibility = student["attendance"] >= 75
    print(f"Examination Eligibility : {'ELIGIBLE' if eligibility else 'NOT ELIGIBLE'}")
    if not eligibility:
        print("Reason: Attendance below 75%.")
    print("====================================")


def add_student():
    print("\n========== ADD STUDENT ==========")
    roll_no = input_nonempty("Enter roll number: ")
    if roll_no in students:
        print("Duplicate roll number. Student was not added.")
        return

    name = input_name()
    marks = [input_marks(subject) for subject in SUBJECTS]
    attendance = input_number("Enter attendance percentage (0-100): ", 0, 100)

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance,
    }
    print("Student added successfully.")


def display_student():
    roll_no = input_nonempty("Enter roll number to search: ")
    print_student_result(roll_no)


def display_all_students():
    if not students:
        print("No student records are available.")
        return

    print("\n================ ALL STUDENTS ================")
    print(f"{'Roll No':<12}{'Name':<20}{'Average':<12}{'Grade':<8}{'Result':<8}")
    print("-" * 60)
    for roll_no, student in students.items():
        summary = get_student_summary(student)
        print(
            f"{roll_no:<12}{student['name']:<20}"
            f"{summary['average']:<12.2f}{summary['grade']:<8}{summary['result']:<8}"
        )
    print("=" * 60)


def class_performance_analysis():
    if not students:
        print("No student records are available.")
        return

    summaries = {
        roll_no: get_student_summary(student)
        for roll_no, student in students.items()
    }
    averages = [summary["average"] for summary in summaries.values()]
    passed = sum(summary["result"] == "PASS" for summary in summaries.values())
    failed = len(students) - passed

    print("\n======= CLASS PERFORMANCE ANALYSIS =======")
    print(f"Total students       : {len(students)}")
    print(f"Overall class average: {sum(averages) / len(averages):.2f}")
    print(f"Highest student avg  : {max(averages):.2f}")
    print(f"Lowest student avg   : {min(averages):.2f}")
    print(f"Passed students      : {passed}")
    print(f"Failed students      : {failed}")
    print(f"Class pass percentage: {(passed / len(students)) * 100:.2f}%")
    print("===========================================")


def find_class_topper():
    if not students:
        print("No student records are available.")
        return

    top_average = max(get_student_summary(s)["average"] for s in students.values())
    toppers = [
        (roll, student)
        for roll, student in students.items()
        if get_student_summary(student)["average"] == top_average
    ]
    print("\n========== CLASS TOPPER ==========")
    for roll_no, student in toppers:
        summary = get_student_summary(student)
        print(f"Name    : {student['name']}")
        print(f"Roll No : {roll_no}")
        print(f"Average : {summary['average']:.2f}")
        print(f"Grade   : {summary['grade']}")
        if len(toppers) > 1:
            print("(Joint topper)")
    print("==================================")


def delete_student():
    roll_no = input_nonempty("Enter roll number to delete: ")
    if students.pop(roll_no, None) is not None:
        print("Student record deleted successfully.")
    else:
        print("Student record not found.")


def update_student_marks():
    roll_no = input_nonempty("Enter roll number: ")
    student = get_student(roll_no)
    if student is None:
        print("Student record not found.")
        return

    print("Enter new marks only for subjects you want to update.")
    for index, subject in enumerate(SUBJECTS):
        answer = input(f"Update {subject} (current {student['marks'][index]:g})? (y/n): ").strip().lower()
        if answer == "y":
            student["marks"][index] = input_marks(subject)

    print("Marks updated successfully.")
    print_student_result(roll_no)


def student_ranking():
    if not students:
        print("No student records are available.")
        return

    records = []
    for roll_no, student in students.items():
        summary = get_student_summary(student)
        records.append((roll_no, student, summary))

    records.sort(key=lambda item: item[2]["average"], reverse=True)

    print("\n=============== STUDENT RANKING ===============")
    print(f"{'Rank':<7}{'Roll No':<12}{'Name':<20}{'Average':<12}{'Grade':<8}")
    print("-" * 59)

    previous_average = None
    rank = 0
    for position, (roll_no, student, summary) in enumerate(records, start=1):
        average = summary["average"]
        if average != previous_average:
            rank = position  # Competition ranking: 1, 1, 3
            previous_average = average
        print(
            f"{rank:<7}{roll_no:<12}{student['name']:<20}"
            f"{average:<12.2f}{summary['grade']:<8}"
        )
    print("=" * 59)


def subject_wise_analysis():
    if not students:
        print("No student records are available.")
        return

    print("\n========== SUBJECT-WISE ANALYSIS ==========")
    for index, subject in enumerate(SUBJECTS):
        subject_marks = [
            (student["marks"][index], roll_no, student["name"])
            for roll_no, student in students.items()
        ]
        marks_only = [item[0] for item in subject_marks]
        highest = max(marks_only)
        lowest = min(marks_only)
        toppers = [item[2] for item in subject_marks if item[0] == highest]
        passed = sum(mark >= 40 for mark in marks_only)
        failed = len(marks_only) - passed

        print(f"\nSubject: {subject}")
        print(f"Class Average  : {sum(marks_only) / len(marks_only):.2f}")
        print(f"Highest Marks  : {highest:g}")
        print(f"Lowest Marks   : {lowest:g}")
        print(f"Topper         : {', '.join(toppers)}")
        print(f"Students Passed: {passed}")
        print(f"Students Failed: {failed}")
        print("-------------------------------------------")
    print("===========================================")


def scholarship_eligibility():
    eligible_students = []
    for roll_no, student in students.items():
        marks = student["marks"]
        average = calculate_average(marks)
        if (
            average >= 85
            and marks[0] >= 80
            and marks[1] >= 80
            and get_result(marks) == "PASS"
        ):
            eligible_students.append((roll_no, student, average))

    print("\n======= SCHOLARSHIP ELIGIBILITY =======")
    if not eligible_students:
        print("No students are eligible for the scholarship.")
    else:
        print("Eligible Students:\n")
        for roll_no, student, average in eligible_students:
            print(f"Roll No : {roll_no}")
            print(f"Name    : {student['name']}")
            print(f"Average : {average:.2f}")
            print("Status  : Eligible\n")
        print(f"Total Eligible Students: {len(eligible_students)}")
    print("=======================================")


def reexamination_management():
    failed_records = []
    for roll_no, student in students.items():
        failed_subjects = [
            (subject, mark)
            for subject, mark in zip(SUBJECTS, student["marks"])
            if mark < 40
        ]
        if failed_subjects:
            failed_records.append((roll_no, student, failed_subjects))

    print("\n======= RE-EXAMINATION LIST =======")
    if not failed_records:
        print("No students have failed any subject.")
        return

    for roll_no, student, failed_subjects in failed_records:
        print(f"\nRoll No: {roll_no}")
        print(f"Name: {student['name']}")
        for subject, mark in failed_subjects:
            print(f"Failed Subject: {subject} | Previous Marks: {mark:g}")

    roll_no = input_nonempty("\nEnter roll number to update (or press Ctrl+C to cancel): ")
    student = get_student(roll_no)
    if student is None:
        print("Student record not found.")
        return

    failed_indices = [i for i, mark in enumerate(student["marks"]) if mark < 40]
    if not failed_indices:
        print("This student has no failed subjects.")
        return

    for index in failed_indices:
        student["marks"][index] = input_marks(SUBJECTS[index])

    print("\nMarks updated successfully!")
    print_student_result(roll_no)


def compare_two_students():
    roll_1 = input_nonempty("Enter first student's roll number: ")
    roll_2 = input_nonempty("Enter second student's roll number: ")

    student_1 = get_student(roll_1)
    student_2 = get_student(roll_2)
    if student_1 is None or student_2 is None:
        print("One or both student records were not found.")
        return
    if roll_1 == roll_2:
        print("Please enter two different roll numbers.")
        return

    name_1, name_2 = student_1["name"], student_2["name"]
    print("\n========== STUDENT COMPARISON ==========")
    print(f"Student 1: {name_1}")
    print(f"Student 2: {name_2}")
    print(f"\n{'Subject':<18}{name_1:<14}{name_2:<14}Better Performer")
    print("-" * 65)

    for subject, mark_1, mark_2 in zip(SUBJECTS, student_1["marks"], student_2["marks"]):
        if mark_1 > mark_2:
            better = name_1
        elif mark_2 > mark_1:
            better = name_2
        else:
            better = "Tie"
        print(f"{subject:<18}{mark_1:<14g}{mark_2:<14g}{better}")

    average_1 = calculate_average(student_1["marks"])
    average_2 = calculate_average(student_2["marks"])
    print("\n----------------------------------------")
    print(f"{name_1} Average: {average_1:.2f}")
    print(f"{name_2} Average: {average_2:.2f}")
    if average_1 > average_2:
        print(f"Overall Result: {name_1} performed better.")
    elif average_2 > average_1:
        print(f"Overall Result: {name_2} performed better.")
    else:
        print("Overall Result: Both students have equal averages.")
    print("========================================")


def attendance_management():
    if not students:
        print("No student records are available.")
        return

    print("\n======= ATTENDANCE MANAGEMENT =======")
    print("Students below 75% attendance:")
    low_attendance = []
    for roll_no, student in students.items():
        if student["attendance"] < 75:
            low_attendance.append((roll_no, student))
            print(
                f"Roll No: {roll_no} | Name: {student['name']} | "
                f"Attendance: {student['attendance']:g}%"
            )

    if not low_attendance:
        print("All students meet the 75% attendance requirement.")

    choice = input("\nDo you want to update a student's attendance? (y/n): ").strip().lower()
    if choice == "y":
        roll_no = input_nonempty("Enter roll number: ")
        student = get_student(roll_no)
        if student is None:
            print("Student record not found.")
        else:
            student["attendance"] = input_number(
                "Enter new attendance percentage (0-100): ", 0, 100
            )
            print("Attendance updated successfully.")
            print_student_result(roll_no)
    print("=====================================")


def export_results_to_csv():
    if not students:
        print("No student records available to export.")
        return

    filename = "student_results.csv"
    headers = [
        "Roll Number", "Student Name", "Python Marks", "Mathematics Marks",
        "English Marks", "Physics Marks", "Data Analytics Marks",
        "Total Marks", "Average", "Grade", "Result",
    ]

    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(headers)
        for roll_no, student in students.items():
            summary = get_student_summary(student)
            writer.writerow([
                roll_no,
                student["name"],
                *student["marks"],
                summary["total"],
                round(summary["average"], 2),
                summary["grade"],
                summary["result"],
            ])

    print(f"CSV file created successfully: {Path(filename).resolve()}")

    # Google Colab download support. This import is optional for local Python.
    try:
        from google.colab import files
        files.download(filename)
    except ImportError:
        print("If running locally, find student_results.csv in the current folder.")
    except Exception as error:
        print(f"File created, but automatic download was unavailable: {error}")



def import_students_from_csv():
    """Import the user's CSV format. Attendance is requested because the file has no attendance column."""
    filename = None

    # In Google Colab, open the upload picker. Otherwise ask for a local path.
    try:
        from google.colab import files
        uploaded = files.upload()
        if not uploaded:
            print("No file was uploaded.")
            return
        filename = next(iter(uploaded))
    except ImportError:
        filename = input_nonempty("Enter CSV file path/name: ")

    required_columns = {
        "Roll No.", "Student Name", "Python", "Maths",
        "English", "Physics", "Data Analytics"
    }
    imported_count = 0
    skipped_count = 0

    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as csv_file:
            reader = csv.DictReader(csv_file)

            if not reader.fieldnames or not required_columns.issubset(set(reader.fieldnames)):
                print("CSV columns do not match the expected format.")
                print("Required columns:", ", ".join(sorted(required_columns)))
                return

            for line_number, row in enumerate(reader, start=2):
                try:
                    roll_no = row["Roll No."].strip()
                    name = row["Student Name"].strip()

                    if not roll_no:
                        raise ValueError("empty roll number")
                    if roll_no in students:
                        print(f"Skipping row {line_number}: duplicate roll number {roll_no}.")
                        skipped_count += 1
                        continue
                    if not name or not any(char.isalpha() for char in name):
                        raise ValueError("invalid student name")

                    marks = [
                        float(row["Python"]),
                        float(row["Maths"]),
                        float(row["English"]),
                        float(row["Physics"]),
                        float(row["Data Analytics"]),
                    ]
                    if not all(0 <= mark <= 100 for mark in marks):
                        raise ValueError("marks must be between 0 and 100")

                    # Attendance is not present in the supplied CSV, so collect it.
                    attendance = input_number(
                        f"Attendance for {name} (Roll No. {roll_no}, 0-100): ",
                        0, 100
                    )

                    students[roll_no] = {
                        "name": name,
                        "marks": marks,
                        "attendance": attendance,
                    }
                    imported_count += 1

                except (ValueError, TypeError, KeyError) as error:
                    print(f"Skipping invalid row {line_number}: {error}")
                    skipped_count += 1

        print("\nCSV import completed.")
        print(f"Imported records: {imported_count}")
        print(f"Skipped records : {skipped_count}")
        print(f"Total students in system: {len(students)}")

    except FileNotFoundError:
        print(f"File not found: {filename}. Check the file name and try again.")
    except OSError as error:
        print(f"Could not read the CSV file: {error}")

def load_initial_students():
    for record in STUDENT_DATA:
        roll_no = str(record["roll_no"]).strip()
        marks = [float(mark) for mark in record["marks"]]
        attendance = float(record["attendance"])
        if (
            roll_no
            and roll_no not in students
            and len(marks) == len(SUBJECTS)
            and all(0 <= mark <= 100 for mark in marks)
            and 0 <= attendance <= 100
            and any(char.isalpha() for char in record["name"])
        ):
            students[roll_no] = {
                "name": record["name"].strip(),
                "marks": marks,
                "attendance": attendance,
            }


def display_menu():
    print("""
=========================================
       ADVANCED STUDENT MANAGEMENT
=========================================
1.  Add Student
2.  Display Student Result
3.  Display All Students
4.  Class Performance Analysis
5.  Find Class Topper
6.  Delete Student
7.  Update Student Marks
8.  Student Ranking
9.  Subject-Wise Analysis
10. Scholarship Eligibility
11. Re-Examination Management
12. Compare Two Students
13. Attendance Management
14. Export Results to CSV
15. Import Students from CSV
16. Exit
=========================================
""")


def main():
    load_initial_students()
    actions = {
        "1": add_student,
        "2": display_student,
        "3": display_all_students,
        "4": class_performance_analysis,
        "5": find_class_topper,
        "6": delete_student,
        "7": update_student_marks,
        "8": student_ranking,
        "9": subject_wise_analysis,
        "10": scholarship_eligibility,
        "11": reexamination_management,
        "12": compare_two_students,
        "13": attendance_management,
        "14": export_results_to_csv,
        "15": import_students_from_csv,
    }

    print("Welcome to the Advanced Student Management System!")

    try:
        while True:

            display_menu()

            choice = input("Enter your choice (1-16): ").strip()

            if choice == "16":
                print("Thank you for using the application!")
                break

            elif choice in actions:
                actions[choice]()

            else:
                print("Invalid choice. Try again.")

    except KeyboardInterrupt:
        print("\n\nProgram interrupted!")
        print("Thank you for using Student Management System.")

    finally:
        print("Application closed.")

if __name__ == "__main__":
    main()