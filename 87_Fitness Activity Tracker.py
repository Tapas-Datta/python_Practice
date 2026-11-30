user = int(input("Enter how many activity records you want to track: "))
date_list = []
activity_list = []
duration_list = []
calories_list = []
count = 0
for i in range(user):
    date = input("Enter date: ")
    date_list.append(date)

    activity = input("Enter activity (Walking, Running, Cycling): ")
    activity_list.append(activity)
    duration = int(input("Enter duration in minutes: "))
    duration_list.append(duration)
    if activity == "Walking":
        calories = duration* 4
        calories_list.append(calories)
    elif activity == "Running":
        calories = duration *10
        calories_list.append(calories)
    elif activity == "Cycling":
        calories =duration * 7
        calories_list.append(calories)
    else:
        calories = 0
        print("Invalid activity")
highest = max(calories_list)
position = calories_list.index(highest)
high_date = date_list[position]
lowest = min(calories_list)
position = calories_list.index(lowest)
low_date = date_list[position]
average_calories = sum(calories_list)/len(calories_list)
for calories in calories_list:
    if calories >= 30:
        count += 1
        
print("Total Activity Recorded: ",user)
print("Total Calories: ",sum(calories_list))
print("Total Duration: ",sum(duration_list))
print("Average Calories: ",average_calories)
print("Highest Calories: ",highest,high_date)
print("Lowest Calories: ",lowest,low_date)
print("More than 30 mint exercise: ",count)
