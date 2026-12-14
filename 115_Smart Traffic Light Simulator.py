vehicle_id_list = []
direction_list = []
def add_vehicle():
    vehicle_id = input("Enter vehicle id: ")
    if vehicle_id in vehicle_id_list or vehicle_id == "":
        print("Please enter a valid vehicle id")
        return
    direction = input("Enter your direction: ").lower()
    if direction not in ["north", "east", "south", "west"]:
        print("Please enter a valid direction")
        return
    direction_list.append(direction)
    vehicle_id_list.append(vehicle_id)
current_light = "north"
def change_light():
    global current_light
    direction_order = ["north", "east", "south", "west"]
    position = direction_order.index(current_light)
    current_light = direction_order[(position + 1) % 4]
    print("Current Green Light:", current_light)
north_count = 0
east_count = 0
south_count = 0
west_count = 0
total_pass = 0
def process_traffic():
    global north_count, east_count, south_count, west_count, total_pass
    for i in range(len(vehicle_id_list) - 1, -1, -1):
        if direction_list[i] == current_light:
            print("ID are to pass:", vehicle_id_list[i],
                  "Direction are:", direction_list[i])
            if current_light == "north":
                north_count += 1
            elif current_light == "east":
                east_count += 1
            elif current_light == "south":
                south_count += 1
            elif current_light == "west":
                west_count += 1
            total_pass += 1
            vehicle_id_list.pop(i)
            direction_list.pop(i)
def display_traffic():
    print("Current Green Light:", current_light)
    for id_1, direction_1 in zip(vehicle_id_list, direction_list):
        print("Vehicle ID:", id_1, "Direction:", direction_1)
def traffic_summary():
    print("North Passed:", north_count)
    print("East Passed:", east_count)
    print("South Passed:", south_count)
    print("West Passed:", west_count)
    print("Total Passed:", total_pass)
while True:
    print("Total pass each direction:", total_pass)
    print("""1. Add Vehicle
2. Change Traffic Light
3. Process Traffic
4. Display Traffic
5. Traffic Summary
6. Exit""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_vehicle()
    elif choice == 2:
        change_light()
    elif choice == 3:
        process_traffic()
    elif choice == 4:
        display_traffic()
    elif choice == 5:
        traffic_summary()
    elif choice == 6:
        break
    else:
        print("Please enter a valid choice")
