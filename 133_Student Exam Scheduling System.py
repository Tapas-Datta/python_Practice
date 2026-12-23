name_list = []
subject_list = []
date_list = []
def add_exam():
    student_name = input("Enter your name: ").strip()
    if student_name == "":
        print("Sorry, name cannot be empty.")
        return
    subject = input("Enter your subject name: ").strip()
    if subject == "":
        print("Sorry, subject cannot be empty.")
        return
    for i in range(len(name_list)):
        if name_list[i] == student_name and subject_list[i] == subject:
            print("This exam is already scheduled.")
            return
    exam_date = input("Enter your exam date (YYYY-MM-DD): ").strip()
    try:
        from datetime import datetime
        datetime.strptime(exam_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return
    name_list.append(student_name)
    subject_list.append(subject)
    date_list.append(exam_date)
    print("Exam added successfully!")
def remove_exam():
    student_name = input("Enter your name: ").strip()
    if not name_list or student_name not in name_list:
        print("Student not found.")
        return
    subject = input("Enter your subject name: ").strip()
    found = False
    for i in range(len(name_list)):
        if name_list[i] == student_name and subject_list[i] == subject:
            name_list.pop(i)
            subject_list.pop(i)
            date_list.pop(i)
            found = True
            print("Exam removed successfully.")
            break
    if not found:
        print("Exam not found.")
def search_exam():
    student_name = input("Enter your name: ").strip()
    found = False
    for i in range(len(name_list)):
        if name_list[i] == student_name:
            print("Name:", name_list[i])
            print("Subject:", subject_list[i])
            print("Exam date:", date_list[i])
            found = True
    if not found:
        print("Student not found.")
def find_exam_by_date():
    exam_date = input("Enter your exam date (YYYY-MM-DD): ").strip()
    found = False
    for i in range(len(date_list)):
        if exam_date == date_list[i]:
            print("Exam date:", date_list[i])
            print("Name:", name_list[i])
            print("Subject:", subject_list[i])
            found = True
    if not found:
        print("No exams found on this date.")
def count_exams():
    total = 0
    for k in date_list:
        total += 1
    print("Total scheduled exams:", total)
def display_schedule():
    if not date_list:
        print("No exams scheduled.")
        return
    for k in range(len(date_list)):
        print("Name:", name_list[k])
        print("Subject:", subject_list[k])
        print("Date:", date_list[k])
        print("--------------------")
while True:
    print("""
1. Add Exam
2. Remove Exam
3. Search Exam
4. Find Exam By Date
5. Count Total Exams
6. Display Schedule
7. Exit
""")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number.")
        continue
    if choice == 1:
        add_exam()
    elif choice == 2:
        remove_exam()
    elif choice == 3:
        search_exam()
    elif choice == 4:
        find_exam_by_date()
    elif choice == 5:
        count_exams()
    elif choice == 6:
        display_schedule()
    elif choice == 7:
        print("Thank you for using this program!")
        break
    else:
        print("Invalid choice.")