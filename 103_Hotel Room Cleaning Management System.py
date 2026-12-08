room_number_list = []
room_type_list = []
def add_room():
    room_number = input("Please enter your room number: ")
    if room_number  in room_number_list:
        print("Please enter valid room number")
        return
    else:
        pass
    room_type = input("Please enter your room type: ")
    if room_type not in ["Single","Double","Suite"]:
        print("Please enter valid room type")
        return
    else:
        room_type_list.append(room_type)
    room_number_list.append(room_number)
    cleaning_status_list.append("Pending")
    return room_number_list,room_type_list
cleaning_status_list = []
def update_cleaning_status():
    room_number = input("Please enter your room number: ")
    if room_number not in room_number_list:
        print("Please enter valid room number")
        return
    else:
        cleaning_status = input("Please enter your cleaning status: ")
        if cleaning_status not in ["Pending", "Cleaned", "In Progress"]:
            print("Please enter valid cleaning status")
            return
        else:
            position = room_number_list.index(room_number)
            cleaning_status_list[position] = cleaning_status
        return cleaning_status_list
def display_records():
    print("Your all room type is: ", room_type_list)
    for room , status in zip(room_number_list, cleaning_status_list):
        print("Room Number is",room ,"|| And Status is", status)

def count_rooms():
    print("Room Number is",len(room_type_list))

def count_cleaned_rooms():
    count = 0
    for i in cleaning_status_list:
        if i == "Cleaned":
            count = count + 1
    print("Cleaned Room Number is",count)
def pending_rooms():
    for j ,number in zip (cleaning_status_list,room_number_list):
        if j == "Pending":
            print("Room Number is",number ,"|| And Status is", j )
def calculate_cleaning_cost():
    cleaning_cost = 0
    for k in cleaning_status_list:
        if k == "Cleaned":
            cleaning_cost += 100
    print("Cleaned Room cost is: ",cleaning_cost)

while True:
    print("1.do you want to add room")
    print("2.do you want to update cleaned room status")
    print("3.do you want to display  room status")
    print("4.do you want to display pending records")
    print("5.do you want count rooms")
    print("6. do you want count cleaned rooms")
    print("7. do you want count pending rooms")
    print("8.q you want to calculate cleaned room cost")
    print("9.do you want to exit")
    choice = int(input("Please enter your choice: "))
    if choice == 1:
        add_room()
    elif choice == 2:
        update_cleaning_status()
    elif choice == 3:
        display_records()
    elif choice == 4:
        pending_rooms()
    elif choice == 5:
        count_rooms()
    elif choice == 6:
        count_cleaned_rooms()
    elif choice == 7:
        pending_rooms()
    elif choice == 8:
        calculate_cleaning_cost()
    elif choice == 9:
        print("Thank you for using this program")
        break
    else:
        print("Please enter valid choice")


  