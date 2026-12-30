user = int(input("Enter how many number you want to add: "))
number_list = []
for i in range(user):
    user_1 =int(input("Enter how many number you want to add: "))
    number_list.append(user_1)
current = [number_list[0]]
best = [number_list[0]]
current_start = 0
best_start = 0
for j in range( 1, len(number_list)):
    if number_list[j] > number_list[j-1]:
        current.append(number_list[j])
    else:
        current = [number_list[j]]
        current_start = j
    if len(current) > len(best):
        best = current.copy()
        best_start = current_start
print("Longest increasing run",best)
print("Starting_index",best_start)
print("Length:", len(best))






