salary_list = []
hours_list = []
name_list = []

user  = int(input("Enter how many user details you have: "))
for i in range(user):
    name = input("Enter your employee name: ")
    name_list.append(name)
    hour = int(input("Enter your hours: "))
    hours_list.append(hour)
    hourly_rate = float(input("Enter your hourly rate: "))
    if hour >40:
        salary = (40 * hourly_rate) + ((hour - 40) * hourly_rate * 1.5)
        salary_list.append(salary)
    else:
        salary = (hour * hourly_rate)
        salary_list.append(salary)
def company_salary(salary_list, hours_list,name_list):
    total_hours = 0
    total_salary = 0
    highest = salary_list[0]
    lowest = salary_list[0]
    for hours in hours_list:
        total_hours += hours
    for j in salary_list:
        total_salary += j
        if j > highest:
            highest = j
        if j < lowest:
            lowest = j
    position = salary_list.index(highest)
    names = name_list[position]
    positon_1 = salary_list.index(lowest)
    name_1 = name_list[positon_1]
    average_salary = total_salary / len(salary_list)
    return total_hours, total_salary ,average_salary ,highest, lowest ,names, name_1
final = company_salary(salary_list, hours_list, name_list)
total_hours, total_salary, average_salary, highest, lowest, names, name_1= final

print("Total employee",len(salary_list))
print("Total Hours",total_hours)
print("Total Salary paid",total_salary)
print("Average salary",average_salary)
print("Highest salary",highest,names)
print("Lowest salary",lowest,name_1)



        