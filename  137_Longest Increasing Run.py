def longest_increasing_run(values):
    current_start = 0
    current_length = 1
    best_start = 0
    best_length = 1
    for i in range(1, len(values)):
        if values[i] > values[i-1]:
            current_length += 1
        else:                         
            
            current_length = 1
            current_start = i
        if current_length > best_length:
            best_start = current_start
            best_length = current_length
    return values[best_start:best_start + best_length]
user =[ 3, 5, 8, 2, 4, 7, 9, 1]
print(longest_increasing_run(user))