
user = int(input("Enter how many number you want to add: "))
number_list = []
for i in range(user):
    number = int(input("Enter the number serially: "))
    number_list.append(number)
new_list = []
rotation = int(input("Enter how many times you want to rotate the number: "))
rotation = rotation % len(number_list)
for i in range(len(number_list) - rotation, len(number_list)):
    new_list.append(number_list[i])
for i in range(0, len(number_list) - rotation):
    new_list.append(number_list[i])
print("Original list:", number_list)
print("Rotated list:", new_list)
