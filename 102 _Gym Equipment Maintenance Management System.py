equipment_name_list = []
equipment_id_list = []
condition_list = []
cost_list = []
date_list = []
def add_equipment():
    equipment_name  = input("Please enter your equipment name: ")
    pass
    equipment_id = input("Please enter your equipment ID: ")
    if equipment_id in equipment_id_list:
        print("Please enter a valid equipment ID")
        return
    else:
        pass
    condition = input("Please enter your condition: ")
    if condition not in ["Good", "Needs Repair", "Under Maintenance" ]:
        print("Please enter a valid condition")
        return
    else:
        equipment_name_list.append(equipment_name)
        equipment_id_list.append(equipment_id)
        condition_list.append(condition)
    return equipment_name_list,equipment_id_list, condition_list
def record_maintenance():
    equipment_id = input("Please enter your equipment ID: ")
    if equipment_id in equipment_id_list:
        cost = int(input("Please enter your maintenance cost: "))
        if cost <   0:
            print("Please enter a valid cost")
            return
        else:
            cost_list.append(cost)
        date = input("Please enter your maintenance date: ")
        date_list.append(date)
    else:
        print("your equipment ID not found")
        return
    
    return equipment_id_list,cost_list,date_list

def display_records():
    print("equipment name:",equipment_name_list)
    print("equipment ID:",equipment_id_list)
    print("equipment condition:", condition_list)
def calculate_total_cost():
    total_cost = sum(cost_list)
    print("total cost:",total_cost)
def count_equipment():
    print("Total number of equipment:",len(equipment_name_list))

def highest_maintenance_cost():
    if not cost_list:
        print("No maintenance records available")
        return
    high_cost = max(cost_list)
    position = cost_list.index(high_cost)
    name = equipment_name_list[position]
    print("highest maintenance cost:",high_cost)
    print("highest maintenance cost:",name)

while True:
    print("1. Add equipment")
    print("2. maintenance records")
    print("3. Display records")
    print("4. Calculate total cost")
    print("5. Count equipment")
    print("6. Highest maintenance cost")
    print("7. Exit")
    choice = input("Please enter your choice: ")
    if choice == "1":
        add_equipment()
    elif choice == "2":
        record_maintenance()
    elif choice == "3":
        display_records()
    elif choice == "4":
        calculate_total_cost()
    elif choice == "5":
        count_equipment()
    elif choice == "6":
        highest_maintenance_cost()
    elif choice == "7":
        exit()
    else:
        print("Please enter a valid choice")