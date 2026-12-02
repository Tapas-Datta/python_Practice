print("1. Add Contact ")
print ("2. Search Contact")
print("3. Update Contact ")
print("4. Delete Contact ")
print ("5. Display All Contacts ")
print("6. Exit ")
name_list = []
number_list = []
while True:
    choice = int(input("Enter your choice: "))
    if choice == 1:
        name = input("Enter Contact Name: ")
        if name not in name_list:
            number = input("Enter Contact Number: ")
            name_list.append(name)
            number_list.append(number)
        else:
            print("Contact Already Exists")
    elif choice == 2:
        search_name = input("Enter Contact Name: ")
        if search_name in name_list:
            position = name_list.index(search_name)
            num = number_list[position]
            print("Contact Number is: ", num)
        else:
            print("Contact Not Found")
            continue
    elif choice == 3:
        search_name = input("Enter Contact Name: ")
        if search_name in name_list:
            position = name_list.index(search_name)
            num = number_list[position]
            num_2 = input("Enter Contact Number: ")
            number_list[position] = num_2
            print("Contact Number updated is: ", num_2)
        else:
            print("Contact Not Found")
            continue
    elif choice == 4:
        search_name = input("Enter Contact Name: ")
        if search_name in name_list:
            position = name_list.index(search_name)
            num_3 = number_list[position]
            name_list.pop(position)
            number_list.pop(position)
            print("Contact Number deleted  is: ", search_name)
            print("Contact Number deleted is: ", num_3)
        else:
            print("Contact Not Found not possible to delete")
            continue
    elif choice == 5:
        for name, number in zip(name_list, number_list):
            print(name, "-", number)
        continue
    elif choice == 6:
        print("Thank You")
        break

