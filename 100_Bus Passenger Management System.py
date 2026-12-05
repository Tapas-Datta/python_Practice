stop_name_list = []
boarding_passenger_list = []
leaving_passengers_list = []
def add_stop():
    stop_name = input("Enter stop name: ")
    if stop_name in stop_name_list:
        print("Stop name already exists")
        return

    boarding_passenger = int(input("Enter boarding passengers: "))
    if boarding_passenger < 0:
        print("Passenger can not be less than zero")
        return

    leaving_passenger = int(input("Enter leaving passengers: "))
    if leaving_passenger < 0:
        print("Passenger can not be less than zero")
        return
    current = sum(boarding_passenger_list) - sum(leaving_passengers_list)
    new_current = current + boarding_passenger - leaving_passenger
    if new_current < 0:
        print("Invalid passenger count")
        return
    elif new_current > 50:
        print("Capacity exceeds 50")
        return
    stop_name_list.append(stop_name)
    boarding_passenger_list.append(boarding_passenger)
    leaving_passengers_list.append(leaving_passenger)

    return stop_name, boarding_passenger, leaving_passenger

def display_records():
    print("All Stop Name:",stop_name_list)
    print("All Boarding passenger:",boarding_passenger_list)
    print("All Leaving Passenger:",leaving_passengers_list)

def calculate_total_boarding():
    total_boarding_passenger = sum(boarding_passenger_list)
    print("Total Boarding Passenger:",total_boarding_passenger)
def calculate_total_leaving():
    total_leaving_passenger = sum(leaving_passengers_list)
    print("Total Leaving Passenger:",total_leaving_passenger)
def current_passengers():
    current_passengers = sum(boarding_passenger_list) - sum(leaving_passengers_list)
    print("Current Passengers:",current_passengers)
def busiest_stop():
    if not boarding_passenger_list:
        print("No records available")
        return
    high = max(boarding_passenger_list)
    position = boarding_passenger_list.index(high)
    name = stop_name_list[position]
    print("Busiest stop Name:",name)
def check_capacity():
    current = sum(boarding_passenger_list) - sum(leaving_passengers_list)

    if current < 0:
        print("Invalid passenger count")
    elif current > 50:
        print("Capacity exceeds 50")
    else:
        print("Capacity is available")

print("=========================================")
print("Bus Passenger Management System")
while True:
    print("do you want to add boarding or leaving passenger details 1 ?(y/n)")
    print("Do you want to see the display record 2 ?(y/n)")
    print("Do you want to display the calculate total boarding 3 ?(y/n)")
    print("Do you want to see the calculate total leaving 4 ?(y/n)")
    print("Do you want to display current passenger 5 ?(y/n)")
    print('do you want to display the busiest stop 6 ?(y/n)')
    print ("Do you wan to see the capacity ?(y/n) then 7")
    print("8. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_stop()
    elif choice == 2:
        display_records()
    elif choice == 3:
        calculate_total_boarding()
    elif choice == 4:
        calculate_total_leaving()

    elif choice == 5:
        current_passengers()
    elif choice == 6:
        busiest_stop()
    elif choice == 7:
        check_capacity()
    elif choice == 8:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice")

