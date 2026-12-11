panel_id_list = []
panel_name_list = []
rated_capacity_list = []
sunlight_hours_list = []
generated_energy_list = []
panel_performance_list = []
panel_status_list = []

def add_panel():
    panel_id = input("Enter panel ID: ")
    if panel_id == "":
        print("Panel ID cannot be empty")
        return
    if panel_id in panel_id_list:
        print("Panel ID already exists")
        return

    panel_name = input("Enter panel name: ")
    if panel_name == "":
        print("Panel name cannot be empty")
        return

    rated_capacity = float(input("Enter rated capacity in kW: "))
    if rated_capacity <= 0:
        print("Rated capacity must be greater than 0")
        return

    sunlight_hours = float(input("Enter sunlight hours: "))
    if sunlight_hours <= 0:
        print("Sunlight hours must be greater than 0")
        return

    generated_energy = float(input("Enter generated energy in kWh: "))
    if generated_energy < 0:
        print("Generated energy cannot be negative")
        return

    performance = (generated_energy / (rated_capacity * sunlight_hours)) * 100

    panel_id_list.append(panel_id)
    panel_name_list.append(panel_name)
    rated_capacity_list.append(rated_capacity)
    sunlight_hours_list.append(sunlight_hours)
    generated_energy_list.append(generated_energy)
    panel_performance_list.append(performance)
    panel_status_list.append("Active")


def update_panel_status():
    panel_id = input("Enter panel ID: ")
    if panel_id not in panel_id_list:
        print("Panel ID does not exist")
        return

    status = input("Enter panel status: ")
    if status not in ["Active", "Maintenance", "Offline"]:
        print("Invalid panel status")
        return

    position = panel_id_list.index(panel_id)
    panel_status_list[position] = status
    print("Panel status updated successfully")


def display_records():
    if not panel_id_list:
        print("No panel records available")
        return

    for panel_id, name, capacity, hours, energy, performance, status in zip(
        panel_id_list, panel_name_list, rated_capacity_list,
        sunlight_hours_list, generated_energy_list,
        panel_performance_list, panel_status_list
    ):
        print("Panel ID:", panel_id,
              "|| Name:", name,
              "|| Capacity:", capacity,
              "|| Sunlight Hours:", hours,
              "|| Generated Energy:", energy,
              "|| Performance:", performance,
              "|| Status:", status)


def calculate_total_energy():
    if not generated_energy_list:
        print("No panel records available")
        return

    total_energy = sum(generated_energy_list)
    print("Total generated energy:", total_energy, "kWh")


def count_active_panels():
    if not panel_status_list:
        print("No panel records available")
        return

    active = 0
    for status in panel_status_list:
        if status == "Active":
            active += 1

    print("Total active panels:", active)


def low_performance_panels():
    if not panel_performance_list:
        print("No panel records available")
        return

    for performance, panel_id, name in zip(
        panel_performance_list, panel_id_list, panel_name_list
    ):
        if performance < 70:
            print("Panel ID:", panel_id,
                  "|| Panel Name:", name,
                  "|| Performance:", performance)


def best_performing_panel():
    if not panel_performance_list:
        print("No panel records available")
        return

    highest = max(panel_performance_list)
    position = panel_performance_list.index(highest)

    print("Best Performing Panel:", panel_name_list[position])
    print("Panel ID:", panel_id_list[position])
    print("Performance:", highest)


while True:
    print("""Welcome to Solar Panel Performance Monitoring System

    1. Add Panel
    2. Update Panel Status
    3. Display Records
    4. Calculate Total Energy
    5. Count Active Panels
    6. Display Low Performance Panels
    7. Find Best Performing Panel
    8. Exit""")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_panel()
    elif choice == "2":
        update_panel_status()
    elif choice == "3":
        display_records()
    elif choice == "4":
        calculate_total_energy()
    elif choice == "5":
        count_active_panels()
    elif choice == "6":
        low_performance_panels()
    elif choice == "7":
        best_performing_panel()
    elif choice == "8":
        print("Thank you for using Solar Panel Performance Monitoring System")
        break
    else:
        print("Invalid Choice")