vehicle_number_list = []
vehicle_type_list = []
total_revenue_list = []
def add_vehicle():
    vehicle_number = input("Enter vehicle number: ")
    if vehicle_number in vehicle_number_list:
        print("Duplicate vehicle number")
        return
    vehicle_type = input("Enter vehicle type input: ")
    if vehicle_type not in ["Car", "Motorcycle", "Bus", "Truck"]:
        print("Invalid vehicle type")
        return
    vehicle_number_list.append(vehicle_number)
    vehicle_type_list.append(vehicle_type)
    if vehicle_type == "Car":
        total_revenue_list.append(2)
    elif vehicle_type == "Motorcycle":
        total_revenue_list.append(1)
    elif vehicle_type == "Bus":
        total_revenue_list.append(5)
    elif vehicle_type == "Truck":
        total_revenue_list.append(8)
    else:
        print("Invalid vehicle type")
        exit()
    return vehicle_number_list, vehicle_type_list ,total_revenue_list

def display_records():
    print("vehicle_number_list", vehicle_number_list)
    print("vehicle_type_list", vehicle_type_list)
def calculate_total_revenue():
    total_revenue = 0
    for revenue in total_revenue_list:
        total_revenue += revenue
    print("total_revenue", total_revenue)

def count_vehicles():
    total_vehicles = len(vehicle_number_list)
    print("Total vehicles passed:", total_vehicles)

def high_toll():
    if not total_revenue_list:
        print("No vehicle records available")
        return
    highest_toll = total_revenue_list[0]
    position = 0
    for x in range(len(total_revenue_list)):
        if total_revenue_list[x] > highest_toll:
            highest_toll = total_revenue_list[x]
            position = x
    name = vehicle_number_list[position]
    print("Highest toll: ", highest_toll)
    print("Highest toll vehicle name: ", name)
while True:
    print("do you want to add vehicle details 1 ?(y/n)")
    print("Do you want to see the display all record 2 ?(y/n)")
    print("Do you want to display the calculate total revenue 3 ?(y/n)")
    print("Do you want to see the calculate total vehicle 4 ?(y/n)")
    print("Do you want to display high toll vehicle details 5 ?(y/n)")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_vehicle()
    elif choice == 2:
        display_records()
    elif choice == 3:
        calculate_total_revenue()
    elif choice == 4:
        count_vehicles()
    elif choice == 5:
        high_toll()
    elif choice == 6:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice")

    



    



