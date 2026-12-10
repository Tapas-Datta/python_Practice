vehicle_reg_number_list = []
session_id_list = []
charger_id_list = []
battery_capacity_list = []
battery_percentage_list = []
target_battery_percentage_list = []
energy_list = []
charging_cost_list = []
session_status_list = []

def add_charging_session():
    rego_number = input("Enter rego number: ")
    if rego_number == "":
        print("Rego number cannot be empty")
        return
    pass
    session_id = input("Enter session id: ")
    if session_id == "":
        print("Session id cannot be empty")
        return
    pass
    if session_id in session_id_list:
        print("Session ID already exists")
        return
    pass
    charger_id = input("Enter charger id: ")
    if charger_id == "":
        print("Charger id cannot be empty")
        return
    if charger_id in charger_id_list:
        print("Charger ID already are using this session")
        return
    pass
    battery_capacity = int(input("Enter battery capacity: ") )
    if battery_capacity <= 0:
        print("Battery capacity cannot be less than 0")
        return
    pass
    battery_percentage = int(input("Enter battery percentage: ") )
    if battery_percentage < 0 and  battery_percentage < 100:
        print("Battery percentage cannot be less than 0 or more than 100")
        return
    pass
    target_battery_percentage = int(input("Enter target battery percentage: ") )
    if target_battery_percentage < 0 and target_battery_percentage < 100:
        print("Target battery percentage cannot be less than 0 or more than 100")
        return
    if target_battery_percentage > battery_percentage:
        print("Target battery percentage exceeds battery percentage")
        return
    pass
    energy =( (target_battery_percentage - battery_percentage) / 100 ) * battery_capacity
    charging_cost = energy * 0.35
    vehicle_reg_number_list.append(rego_number)
    session_id_list.append(session_id)
    charger_id_list.append(charger_id)
    battery_capacity_list.append(battery_capacity)
    battery_percentage_list.append(battery_percentage)
    target_battery_percentage_list.append(target_battery_percentage)
    energy_list.append(energy)
    charging_cost_list.append(charging_cost)
    session_status_list.append("charging")
def update_session_status():
    session_id = input("Enter session id: ")
    if session_id not in session_id_list or session_id == "":
        print("Session id is not valid")
        return
    else:
        status = input("Enter status: ")
        if status not in ["charging","completed","cancelled"]:
            print("Status is not valid")
            return
        else:
            position = session_id_list.index(session_id)
            session_status_list[position] = status
            if session_status_list[position] != "charging":
                print("Only charging sessions can be updated")
                return

def display_records():
    print("Charging Station Management System")
    print("vehicle_reg_number_list: ", vehicle_reg_number_list)
    print("session_id_list: ", session_id_list)
    print("charger_id_list: ", charger_id_list)
    print("battery_capacity_list: ", battery_capacity_list)
    print("battery_percentage_list: ", battery_percentage_list)
    print("target_battery_percentage_list: ", target_battery_percentage_list)
    print("energy_list: ", energy_list)
    print("charging_cost_list: ", charging_cost_list)
    print("session_status_list: ", session_status_list)
def calculate_total_revenue():
    if not charging_cost_list:
        print("Cost list is empty")
    else:
        total_revenue = 0
        for cost, status in zip(charging_cost_list, session_status_list):
            if status == "completed":
                total_revenue += cost
def count_active_sessions():
    if not session_status_list:
        print("Session list is empty")
        return
    active = 0
    for status in session_status_list:
        if status == "charging":
            active += 1
    print("Total active sessions: ", active)
def high_energy_sessions():
    for energy ,vehicle in zip(energy_list,vehicle_reg_number_list):
        if energy > 20:
            print("Energy kwh is : ", energy,"||vehicle rego number is : ", vehicle)

def highest_cost_session():
    if not charging_cost_list:
        print("Cost list is empty")
        return
    else:
        i = max(charging_cost_list)
        name = vehicle_reg_number_list.index(i)
        print("Highest energy session : ", name, "cost for that is: ", i)

while True:
    print("""Welcome to EV Charging Station Management System1. Add Charging Session
2. Update Session Status
3. Display All Records
4. Calculate Total Revenue
5. Count Active Sessions
6. Display High Energy Sessions
7. Find Highest Cost Session
8. Exit""")

    choice = input("Enter your choice: ")
    if choice == "1":
        update_session_status()
    elif choice == "2":
        display_records()
    elif choice == "3":
        calculate_total_revenue()
    elif choice == "4":
        count_active_sessions()
    elif choice == "5":
        high_energy_sessions()
    elif choice == "6":
        highest_cost_session()
    elif choice == "7":
        print("Thank you for using EV Charging Station Management System")
        break
    else:
        print("Invalid Choice")





    