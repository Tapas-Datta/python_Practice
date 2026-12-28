user_list = []
for i  in range ( 1, 11):
    user = int(input("Please enter your number "))
    user_list.append(user)
print(user_list)

rever_list = []
for j in range(9, -1, -1):
    rever_list.append(user_list[j])
print(rever_list)

