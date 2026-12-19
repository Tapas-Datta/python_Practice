number_list = []
def add_number():
    user = int(input("Enter the number serially: "))
    number_list.append(user)

best = []
def find_longest_subsequence():
    global best
    if not number_list:
        print("The list is empty. Please add numbers first.")
        best = []
        return
    current = [number_list[0]]
    best = [number_list[0]]
    for i in range(1, len(number_list)):
        if number_list[i] > number_list[i-1]:
            current.append(number_list[i])
        else:
            current = [number_list[i]]
        if len(current) > len(best):
            best = current.copy()
    print("sequence list is: ",best)
def find_subsequence_length():
    global best
    print("Length of subsequence is: ",len(best))

def display_results():
    global best,number_list
    print("Original list is: ",number_list)
    print("subsequence is: ",best)
while True:
    print(""" 1. Add Number
2. Find Longest Increasing Subsequence
3. Find Subsequence Length
4. Display Results
5. Exit""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_number()
    elif choice == 2:
        find_longest_subsequence()
    elif choice == 3:
        find_subsequence_length()
    elif choice == 4:
        display_results()
    elif choice == 5:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice")


