user = int(input("Enter how many number you want to add:"))
list_1 = []
for i in range(user):
    user_1 = int(input("Enter the number:"))
    list_1.append(user_1)
current = [list_1[0]]
best = [list_1[0]]
current_start =0
best_start = 0
for i in range(1, len(list_1)):
    if list_1[i] > list_1[i-1]:
        current.append(list_1[i])
    else:
        current =[list_1[i]]
        current_start = i
    if len(current) > len(best):
        best = current.copy()
        best_start = current_start
print("Longest increasing sequence:", best)
print("starting index is: ", best_start)
print("Length:", len(best))

