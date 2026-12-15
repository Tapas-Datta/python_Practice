password_list  = []
def add_password():
    password = input("Enter your password: ")
    if password == "" or len(password) < 8 or password in password_list:
        print("Password is not valid")
        return
    else:
        password_list.append(password)
    return password_list
def check_password_strength():
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False
    for password in password_list:
        for i in password:
            if i.isupper():
                has_upper = True
            elif i.islower():
                has_lower = True
            elif i.isdigit():
                has_digit = True
            else:
                has_symbol = True
    count = sum([has_upper, has_lower, has_digit, has_symbol])
    if count >= 4:
        print("Password is strong")
    elif count >= 3:
        print("Password medium")
    else:
        print("Password is weak")
    return count
def count_character_types():
    global password_list
    upper_count = 0
    lower_count = 0
    digit_count = 0
    symbol_count = 0
    for password in password_list:
        for i in password:
            if i == i.upper():
                upper_count += 1
            elif i == i.lower():
                lower_count += 1
            elif i == i.isdigit():
                digit_count += 1
            else:
                symbol_count += 1
    return upper_count , lower_count, digit_count, symbol_count
def display_results():
    print("Password is :",password_list)
    print("Password strength is :",check_password_strength())
    print("upper count",count_character_types())
while True:
    print("""1. Add Password
2. Check Password Strength
3. Count Character Types
4. Find Strongest Password
5. Display Results
6. Exit""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_password()
    elif user_choice == 2:
        check_password_strength()
    elif user_choice == 3:
        count_character_types()
    elif user_choice == 5:
        display_results()
    elif user_choice == 6:
        break



        