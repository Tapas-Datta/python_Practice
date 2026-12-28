attendance_list = []
for i in range(1, 6):
    student = []
    for j in range(1, 8):
        user = int(input(f"student {i} attendance either present 1 or absent 0 {j}: "))
        student.append(user)
    attendance_list.append(student)
new_attendance_list = []
for i in range(len(attendance_list)):
    total = 0
    for j in range(len(attendance_list[i])):
        if attendance_list[i][j] == 1:
            total += 1
    if total >= 5:
        new_attendance_list.append(i+1)
print("Students attended at least 5 days:", new_attendance_list)