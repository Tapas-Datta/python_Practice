plant_track = int(input("Enter how many plants you want to track?"))
name_list = []
count = 0
count_1 = 0
count_2 = 0
over_due_list = []
over_due_name_list = []
for plant in range(plant_track):
    name = input("Enter plant name: ")
    name_list.append(name)
    print("Plant Name: ", name)
    watering_interval = int(input("Enter watering interval: "))
    last_water = int(input("Enter last watering: "))
    left = watering_interval - last_water
    if last_water > watering_interval:
        result = last_water - watering_interval
        count = count + 1
        over_due_list.append(result)
        over_due_name_list.append(name)
        print("Overdue", result,"Days")
    elif last_water < watering_interval:
        result_1 = watering_interval - last_water
        count_1 = count_1 + 1
        print("days remaining", result_1,"Days")
    else:
        result_2 = last_water - watering_interval
        count_2 = count_2 + 1
        print("today",result_2,"Days")
print("our plants", name_list)
print("Total Plants: ", plant_track)
print("Total overdue Days: ", count)
print("total not due Days: ", count_1)
print("total toDays: ", count_2)
if over_due_list:
    high = max(over_due_list)
    position = over_due_list.index(high)
    name_1 = over_due_name_list[position]
    print("Most Overdue Plant:", name_1)
    print("Overdue By:", high, "Days")
else:
    print("No Overdue Plants")


    
    
