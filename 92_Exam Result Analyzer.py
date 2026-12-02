name_list = []
sub_marks = []
count = 0
count_1 = 0
valid = True
user = int(input("Enter how many students details you want : "))
for i in range(user):
    name = input("Enter Name : ")
    name_list.append(name)
    sub_1 = int(input("Enter 1st Subject : "))
    sub_2 = int(input("Enter 2nd Subject : "))
    sub_3 = int(input("Enter 3rd Subject : "))
    for j in sub_1, sub_2, sub_3:
        if j > 100 or j < 0:
            print("Please enter a valid value")
            valid = False
            break
    if not valid:
        continue
    total_marks = sub_1 + sub_2 + sub_3
    sub_marks.append(total_marks)
    average_marks = total_marks / 3
    if sub_1 < 40 or sub_2 < 40 or sub_3 < 40:
        result  =  "you are failed"
    else:
        result = "you are passed"
    if sub_1 < 40 or sub_2 < 40 or sub_3 < 40:
        count += 1
    else:
        count_1 += 1
    print("Total Marks: ",total_marks)
    print(f"Average Marks: {average_marks:.2f}")
    print("Result: ", result)
high = max(sub_marks)
position = sub_marks.index(high)
name_1 = name_list[position]
low = min(sub_marks)
position = sub_marks.index(low)
name_2 = name_list[position]
total_marks = sum(sub_marks)
average_marks = total_marks / len(sub_marks)
print("Total Marks: ",total_marks)
print("Average Marks: ",average_marks)
print("Highest marks student name: ",name_1)
print("Lowest marks student name: ",name_2)
print(f"Average Marks: {average_marks:.2f}")
print("Total pass",count_1)
print("Total fail",count)

    

