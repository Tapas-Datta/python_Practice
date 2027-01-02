
def average(values):
    total = 0
    for k in  values:
        total += k
    avg = total / len(values)
    return avg
def count_above(values, threshold):
    count = 0
    for m in values:
        if m > threshold:
            count += 1
    return count
def extremes(values):
    high = values[0]
    low = values[0]
    for l in values:
        if l > high:
            high = l
        if l < low:
            low = l
    return high,low

user = int(input("Enter how many: "))
value_1 = []
for i in range (user):
    user_1 = int(input("Enter the number serially: "))
    value_1.append(user_1)
no =int(input("Enter the threshold values: "))
final = average(value_1)
final_1 = count_above(value_1,no)
final_2 = extremes( value_1)
print("Average is: ",final)
print("Count_above",final_1)
print("extreme is: ",final_2)


