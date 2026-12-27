number_list = []
for i in range(10):
    user = int(input("Enter the number: "))
    number_list.append(user)
current = [number_list[0]]
best = [number_list[0]]
current_start = 0
best_start = 0
for i in range(1, len(number_list)):
    if number_list[i] > number_list[i-1]:
        current.append(number_list[i])
    else:
        current = [number_list[i]]
        current_start = i
    if len(current) > len(best):
        best = current.copy()
        best_start = current_start


print("Longest increasing sequence:", best)
print("Starting index:", best_start)
print("Length:", len(best))


