# [4, 7, 9, 3, 5, 8, 10, 2, 6, 1]
# Longest increasing sequence: [3, 5, 8, 10]
# Starting index: 3
# Length: 4
number_list = []
for i in range( 1,10):
    user = int(input("Enter the number serially: "))
    number_list.append(user)
current  = [number_list[0]]
best = [number_list[0]]
current_start = 0
best_start = 0
for j in range(len(number_list)):
    if number_list[j] > number_list[j -1]:
        current.append(number_list[j])
    else:
        current = [number_list[j]]
        current_start = j
    if len(current) > len(best):
        best = current.copy()
        best_start =current_start
print("Longest increasing sequence:", best)
print("Starting index:", best_start)
print("Length:", len(best))




    