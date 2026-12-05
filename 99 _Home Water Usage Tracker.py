date_list = []
water_usage_list = []
def add_uses():
    date = input("Whats the date: ")
    if date not in date_list:
        pass
    else:
        print("Please enter a valid date")
        exit()
    water_usage = int(input("Whats the water usage: "))
    if water_usage <= 0 :
        print("Please enter a valid water usage")
        exit()
    else:
        water_usage_list.append(water_usage)
        date_list.append(date)
    return date_list, water_usage_list
def display_usage():
    print("\nWater Usage list",water_usage_list)
    print("Date List",date_list)

def calculate_total():
    total = 0
    for water_usage in water_usage_list:
        total += water_usage
    print("Total Water Usage",total)
def calculate_average():
    if len(water_usage_list) == 0:
        print("No water usage data available")
    else:
        total = sum(water_usage_list)
        average = total / len(water_usage_list)
        print("Average Water Usage", average)
def highest_low_usage():
    if len(water_usage_list) == 0:
        print("No water usage data available")
        return
    high_usage = water_usage_list[0]
    lowest_usage = water_usage_list[0]
    for water_use in water_usage_list:
        if water_use > high_usage:
            high_usage = water_use
        if water_use < lowest_usage:
            lowest_usage = water_use
    print("Highest Water Usage",high_usage)
    print("Lowest Water Usage",lowest_usage)
def display_high_usage():
    more_than_200_list= []
    more_than_200_date = []
    for position, water in enumerate(water_usage_list):
        if water > 200:
            more_than_200_list.append(water)
            more_than_200_date.append(date_list[position])
    print("More Than 200 Water Usage ",more_than_200_list)
    print("More Than 200 Water Usage date",more_than_200_date)

print("=========================================")
print("Water Usage Tracker")
while True:
    print("do you want to add the water usage 1 ?(y/n)")
    print("Do you want to see the total uses 2 ?(y/n)")
    print("Do you want to display the average uses 3 ?(y/n)")
    print("Do you want to highest usage 4 ?(y/n)")
    print("Do you want to display the lowest usage 5 ?(y/n)")
    print('do you want to display the highest usage 6 ?(y/n)')
    print("7. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_uses()
    elif choice == 2:
        display_usage()
    elif choice == 3:
        calculate_total()
    elif choice == 4:
        calculate_average()
    elif choice == 5:
        highest_low_usage()
    elif choice == 6:
        display_high_usage()
    elif choice == 7:
        print("Thank you for using Water Usage Tracker")
        break
    else:
        print("Please enter a valid choice")





            
