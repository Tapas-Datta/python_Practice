number_list = []
user = int(input("Enter how many marks you want to add: "))
for i in range(user):
    user_1= int(input("Enter marks: "))
    if user_1 > 30 or user_1 < 0:
        print("Please enter a valid number")
    else:
        number_list.append(user_1)
def marks(number_list):
    total = 0
    passed = 0
    failed =0
    highest = number_list[0]
    lowest = number_list[0]
    for number in number_list:
        total += number
        if number >= 18:
            passed += 1
        else:
            failed += 1
        if number > highest:
            highest = number
        if number < lowest:
            lowest = number

    average = total / len(number_list)
    return highest,lowest,average,passed,failed
final = marks(number_list)
high ,low,avg,pass_1,fail_1 = final
print("Highest marks: ",high)
print("Lowest marks: ",low)
print("Average marks: ",avg)
print("Passed marks: ",pass_1)
print("Failed marks: ",fail_1)