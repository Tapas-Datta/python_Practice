user  = int(input("How many days weather details you want to add: "))
hot_days_list = []
hig_temp_list = []
low_temp_list = []
average_list = []
total_rainfall = []
date_list = []
count = 0
count_1  = 0
for i in range (user):
    date = int(input("Enter date: "))
    date_list.append(date)
    max_temp = int(input("Enter max temp: "))
    hig_temp_list.append(max_temp)
    min_temp = int(input("Enter min temp: "))
    low_temp_list.append(min_temp)
    rainfall = int(input("Enter rainfall: "))
    total_rainfall.append(rainfall)
    average_temp = (max_temp + min_temp) / 2
    average_list.append(average_temp)

    print("Average Temperature", average_temp)
    print("Temperature Difference", max_temp - min_temp)
    if max_temp > 35:
        count += 1
        print("Hot Day")
        hot_days_list.append(date)
    else:
        print("Normal Day")
    if rainfall > 0 :
        count_1 += 1
        print("Rainy day")

total_avg_tem = sum(average_list) / len(average_list)
highest_temp = max(hig_temp_list)
position = hig_temp_list.index(highest_temp)
highest_date = date_list[position]

lowest_temp = min(low_temp_list)
position_1= low_temp_list.index(lowest_temp)
lowest_date = date_list[position_1]
streak = []
longest_streak = 0
current_streak = 0
for temp in hig_temp_list:
    if temp >= 35:
        current_streak += 1
        if current_streak > longest_streak:
            longest_streak = current_streak
    else:
        current_streak = 0
print("Total Days Recorded",user)
print("Average Temperature",total_avg_tem)
print("Highest Temperature",highest_temp,highest_date)
print("Lowest Temperature",lowest_temp,lowest_date)
print("Total Rainfall",sum(total_rainfall))
print("Number of hot days",count)
print("number of rainfall",count_1)
print("Longest hot-day streak", longest_streak)





