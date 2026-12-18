number_List  = []
def add_number():
    user  = int(input("Enter the number serially: "))
    number_List.append(user)
window_size = 0
def set_window_size():
    global window_size
    number = int(input("Enter the window size: "))
    if number <= 0:
        print("Invalid input")
        return
    elif number > len(number_List):
        print("Invalid window size")
        return
    else:
        window_size = number
def find_maximum_sum():
    position = 0
    global number_List
    if window_size <= 0 or window_size > len(number_List):
        print("Invalid window size")
        return
    max_sum = sum(number_List[:window_size])
    current_sum = max_sum
    for i in range(window_size, len(number_List)):
        current_sum += number_List[i]
        current_sum -= number_List[i-window_size]
        if current_sum > max_sum:
            max_sum = current_sum
            position = i - window_size + 1
    print("Maximum Subarray:", number_List[position:position + window_size])
def find_minimum_sum():
    position = 0
    global number_List
    if window_size <= 0 or window_size > len(number_List):
        print("Invalid window size")
        return
    min_sum = sum(number_List[:window_size])
    current_sum = min_sum
    for i in range(window_size,len(number_List)):
        current_sum += number_List[i]
        current_sum -= number_List[i-window_size]
        if current_sum < min_sum:
            min_sum = current_sum
            position = i - window_size + 1
    print("Minimum Subarray:", number_List[position:position + window_size])
def display_results():
    global number_List
    print("Number list is: ", number_List)
    print("Number list is:", number_List)
    print("Window size is:", window_size)
while True:
    print("""1. Add Number
2. Set Window Size
3. Find Maximum Sum Subarray
4. Find Minimum Sum Subarray
5. Display Results
6. Exit""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_number()
    elif choice == 2:
        set_window_size()
    elif choice == 3:
        find_maximum_sum()
    elif choice == 4:
        find_minimum_sum()
    elif choice == 5:
        display_results()
    elif choice == 6:
        break
    else:
        print("Invalid choice")

    
