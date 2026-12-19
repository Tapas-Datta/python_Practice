number_list = []
def add_number():
    user = int(input("Enter a number: "))
    number_list.append(user)

right_rotate_list = []
left_rotate_list = []
left_count  = 0
right_count  =0
def rotate_list():
    global left_count, right_count, left_rotate_list, right_rotate_list
    if not number_list:
        print("The list is empty. Add numbers first.")
        return
    direction = input("Do you want to left or right rotate: ").strip().lower()
    steps = int(input("How many positions do you want to rotate: "))
    k = steps % len(number_list)
    if direction == "left":
        left_count += steps
        left_rotate_list = number_list[k:] + number_list[:k]
        print("Left rotated list:", left_rotate_list)
    elif direction == "right":
        right_count += steps
        right_rotate_list = number_list[-k:] + number_list[:-k]
        print("Right rotated list:", right_rotate_list)
    else:
        print("Invalid direction. Please enter 'left' or 'right'.")
def search_number():
    global number_list , right_rotate_list, left_rotate_list
    user = input("Enter left or right: ").strip().lower()

    if user == "left":
        if not left_rotate_list:
            print("Please rotate left first")
            return
        left_rotate = int(input("Enter the number: "))
        if left_rotate in left_rotate_list:
            position = left_rotate_list.index(left_rotate)
            print("Index:", position, "Originally it was:", number_list.index(left_rotate))
        else:
            print("Not Found")
    elif user == "right":
        right_rotate = int(input("Enter the number: "))
        position= right_rotate_list.index(right_rotate)
        print("index: ", position,"Originally it was: ",number_list.index(user))
def find_rotation_count():
    global left_count ,right_count
    print("total left count", left_count)
    print("total right count", right_count)
    
def display_results():
    print("Original number: ", number_list)
    print("Right rotated number: ", right_rotate_list)
    print("Left rotated number: ", left_rotate_list)

while True:
    print("""1. Add Number
    2. Rotate 
    3.search number
    4. Find Rotation Count
    5. Display Results
    6. Exit""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_number()
    elif choice == 2:
        rotate_list()
    elif choice == 3:
        search_number()
    elif choice == 4:
        find_rotation_count()
    elif choice == 5:
        display_results()
    elif choice == 6:
        print("Thank you for using this program")
        break
    else:
        print("Invalid choice")
