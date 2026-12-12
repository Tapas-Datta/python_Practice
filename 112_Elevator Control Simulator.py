request_list = []
current_floor = 0
total_floors_travelled = 0
completed_requests = 0
def request_floor():
    user = int(input("Enter your destination floor: "))
    if user < 0 or user > 10:
        print("Invalid floor. Floor must be between 0 and 10")
        return
    if user in request_list:
        print("Your request is already selected")
        return
    if user == current_floor:
        print("You cannot select the current floor")
        return
    request_list.append(user)
    print("Floor request successfully added")
def run_elevator():
    global current_floor, total_floors_travelled, completed_requests
    if len(request_list) == 0:
        print("No pending requests")
        return
    while request_list:
        nearest_floor = request_list[0]
        for floor in request_list:
            if abs(floor - current_floor) < abs(nearest_floor - current_floor):
                nearest_floor = floor
            elif abs(floor - current_floor) == abs(nearest_floor - current_floor):
                if floor < nearest_floor:
                    nearest_floor = floor
        distance = abs(nearest_floor - current_floor)
        total_floors_travelled += distance
        current_floor = nearest_floor
        completed_requests += 1
        print("Elevator reached floor:", current_floor)
        request_list.remove(nearest_floor)
    print("All requests completed")
def display_status():
    print("Current Floor:", current_floor)
    print("Pending Requests:", request_list)
    print("Total Floors Travelled:", total_floors_travelled)
def show_trip_summary():
    print("Completed Requests:", completed_requests)
    print("Total Floors Travelled:", total_floors_travelled)
    print("Current Floor:", current_floor)
while True:
    print("""
Welcome to Elevator Control Simulator
1. Request Floor
2. Run Elevator
3. Display Status
4. Trip Summary
5. Exit
""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        request_floor()
    elif choice == 2:
        run_elevator()
    elif choice == 3:
        display_status()
    elif choice == 4:
        show_trip_summary()
    elif choice == 5:
        print("Thank you for using Elevator Control Simulator")
        break
    else:
        print("Invalid Choice")