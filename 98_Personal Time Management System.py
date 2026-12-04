
activity_name_list = []
activity_hours_list = []
priority_list = []

def add_activity():
    activity_name = input("Enter Activity Name: ")
    if activity_name  in activity_name_list:
        print("Activity already exists")
        exit()
    else:
        activity_name_list.append(activity_name)

    activity_hours = int(input("Enter Activity Hours: "))
    if activity_hours <= 0 :
        print("Activity Hours cannot be negative")
        exit()
    else:
        activity_hours_list.append(activity_hours)

    priority = input("Enter Priority: ")
    if priority not in ["High", "Medium", "Low"]:
        print("Priority must be one of High, Medium, Low")
        exit()
    else:

        priority_list.append(priority)
        
complete_activity_list = []
def complete_activity():
    count_complete_activity = 0
    activity_name = input("Enter Activity Name: ")
    if activity_name in activity_name_list:
        if activity_name not in complete_activity_list:
            complete_activity_list.append(activity_name)
            print("Activity Completed")
        else:
            print("Already Completed")
    else:
        print("Complete Activity does not exist or duplicate: ")
def search_activity():
    activity_name = input("Enter Activity Name: ")
    if activity_name in activity_name_list:
        print("Activity name is", activity_name)
    else:
        print("Activity name does not exist or duplicate: ")
def display_activities():
    print("all Activity Name is", activity_name_list)
    print("Complete Activity is", complete_activity_list)
    print("Activity left is: ",len(activity_name_list) - len(complete_activity_list))
def calculate_total_time():
    total_time = 0
    for hours in activity_hours_list:
        total_time += hours
    print("Total Time is: ",total_time)
def display_pending():
    for activity in activity_name_list:
        if activity not in complete_activity_list:
            print("Pending Activity:", activity)
    

while True:
    print("\n1. Add Activity")
    print("2. Complete Activity")
    print("3. Search Activity")
    print("4. Display Activities")
    print("5. Calculate Total Time")
    print("6. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_activity()
    elif choice == 2:
        complete_activity()
    elif choice == 3:
        search_activity()
    elif choice == 4:
        display_activities()
    elif choice == 5:
        calculate_total_time()
    elif choice == 6:
        display_pending()
    elif choice == 7:
        break
    else:
        print("Invalid Choice")


    