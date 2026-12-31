student_list = []
for i in range(1, 6):
    attendance_record = []
    count = 0
    for j in range(1, 8):
        attendance = int(input(f"Day {j}, enter 1 for present or 0 for absent: "))
        if attendance == 1:
            count += 1
        attendance_record.append(attendance)
    if count == 7:
        print("This student attended all days")
    elif count >= 5:
        print("This student attended 5 or more days")

    student_list.append(attendance_record)
    print(f"Student no. {i} lessons attended: {count}")

print("Student list:", student_list)