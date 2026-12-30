
number_list = []
user_1 = int(input("Enter how many numbers you want to add: "))
for i in range(user_1):
    user_2 = int(input("Enter measurement: "))
    number_list.append(user_2)
threshold = int(input("Enter the threshold: "))
def indexes_above(number_list, threshold):
    index_list = []
    for k in range(len(number_list)):
        if number_list[k] > threshold:
            index_list.append(k)
    return index_list
def longest_run_above(number_list, threshold):
    current = []
    best = []
    for m in range(len(number_list)):
        if number_list[m] > threshold:
            current.append(number_list[m])
        else:
            if len(current) > len(best):
                best = current.copy()
            current = []

    if len(current) > len(best):
        best = current.copy()
    if len(best) == 0:
        return 0, 0
    total = 0
    for k in best:
        total += k
    average = total / len(best)
    return len(best), average
index_list = indexes_above(number_list, threshold)
print("Above threshold:", len(index_list))
print("Indexes:", index_list)
length, average = longest_run_above(number_list, threshold)
if length == 0:
    print("Longest run length: 0")
    print("No run above threshold.")
else:
    print("Longest run length:", length)
    print("Longest run average: {:.2f}".format(average))
