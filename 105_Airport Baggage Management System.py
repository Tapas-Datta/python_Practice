passenger_name_list = []
baggage_id_list = []
baggage_weight_id_list = []
baggage_status_list = []

def add_baggage():
    passengers_name = input("Please enter your passengers name: ")
    if passengers_name == "":
        print("Passenger name cannot be blank")
        return
    pass
    baggage_id = input("Please enter your baggage id: ")
    if baggage_id not in baggage_id_list:
        pass
    else:
        print("Baggage ID already exists")
        return
    if baggage_id == "":
        print("Baggage ID cannot be blank")
        return

    baggage_weight_id = int(input("Please enter your baggage weight id: "))
    if baggage_weight_id <= 0:
        print("Baggage weight can not be less than zero")
        return
    else:
        pass
    passenger_name_list.append(passengers_name)
    baggage_id_list.append(baggage_id)
    baggage_weight_id_list.append(baggage_weight_id)
    baggage_status_list.append("Received")
def update_baggage_status():
    baggage_id = input("Please enter your baggage id: ")
    if baggage_id not in baggage_id_list:
        print("Baggage ID does not exist")
        return
    else:
        update_baggage_list = input("Please enter your update baggage status: ")
        position = baggage_id_list.index(baggage_id)
        if update_baggage_list not in ["Received", "Processing", "Loaded"]:
            print("Invalid baggage status")
            return

        baggage_status_list[position] = update_baggage_list
def display_records():
    print("Name list is: ", passenger_name_list)
    print("ID list is: ", baggage_id_list)
    print("Weight id list is: ", baggage_weight_id_list)
    print("Status list is: ", baggage_status_list)

def calculate_total_weight():
    total_weight = 0
    for weight in baggage_weight_id_list:
        total_weight += weight
    print("Total weight is: ", total_weight)

def count_baggage():
    print("Number of baggage ids is: ", len(baggage_id_list))

def heavy_baggage():
    for weight ,name in zip ( baggage_weight_id_list, passenger_name_list ):
        if weight > 20:
            print("Passenger name is: ", name,"|| weight is: ", weight)

def highest_weight_baggage():
    if not baggage_weight_id_list:
        print("No baggage records available")
        return
    j = max(baggage_weight_id_list)
    for weight,name  in zip (  baggage_weight_id_list, passenger_name_list ):
        if weight == j:
            print("Passenger name is: ", name,"|| weight is: ", j)

while True:
    print("Welcome to the Airport Baggage Management System")
    print("1. Add a baggage")
    print("2. Update a baggage status")
    print("3. do you want to display the baggage records")
    print("4. do you want to calculate total weight")
    print("5. do you want to count the number of baggage ids")
    print("6. do you want to heavy baggage")
    print("7. do you want to se the highest weight baggage")
    choice = int(input("Please enter your choice: "))
    if choice == 1:
        add_baggage()
    elif choice == 2:
        update_baggage_status()
    elif choice == 3:
        display_records()
    elif choice == 4:
        calculate_total_weight()
    elif choice == 5:
        count_baggage()
    elif choice == 6:
        heavy_baggage()
    elif choice == 7:
        highest_weight_baggage()
    elif choice == 8:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice")



                                