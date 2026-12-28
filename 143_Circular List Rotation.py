number_list = []
for i in range(1,9):
    user = int(input("Enter the number serially"))
    number_list.append(user)

rotation_list = []
rotation = int(input("Enter how many times you want to rotate: "))
for k in range(len(number_list)):
    rotation_list.append(number_list[(k - rotation) % len(number_list)])

print(rotation_list)

