user = int(input("Enter the number of the seat you have in your restaurant: "))
name_list = []
table_number_list = []
reservation_time_list  = []
print("1. Add Reservation ")
print("2. Search Reservation")
print("3. Cancel Reservation ")
print("4. Check Available Tables ")
print("5. Display All Reservations")
print("6. Exit ")
while True:
    choice = int(input("Enter the choice : "))
    if choice == 1:
        name = input("Enter the name of the customer: ")
        reservation_time = input("Enter the reservation time of the customer: ")
        table_number = int(input("Enter the table number of the customer: "))

        if table_number <= user and table_number > 0:
            if (table_number, reservation_time) not in zip(table_number_list, reservation_time_list):
                name_list.append(name)
                table_number_list.append(table_number)
                reservation_time_list.append(reservation_time)
            else:
                print("Table Already Reserved!")
        else:
            print("Invalid Table Number")
    elif choice == 2:
        name_3 = input("Enter the name of the customer: ")
        if name_3 in name_list:
            position_1 = name_list.index(name_3)
            print("Customer Name:", name_3)
            print("Table Number:", table_number_list[position_1])
            print("Reservation Time:", reservation_time_list[position_1])
    elif choice == 3:
        name_1 = input("Enter the name of the customer: ")
        if name_1  in name_list:
            position = name_list.index(name_1)
            name_list.pop(position)
            table_number_list.pop(position)
            reservation_time_list.pop(position)
            print("Reservation Cancelled!")
    elif choice == 4:
        for i in range(1, user + 1):
            if i not in table_number_list:
                print("Available Table:", i)
    elif choice == 5:
        print("Names are: ",name_list)
        print("The available tables are:",table_number_list)
        print("the reservation time are ",reservation_time_list)
    elif choice == 6:
        print("Thank you for your time")
        break


        
           
 
    
    