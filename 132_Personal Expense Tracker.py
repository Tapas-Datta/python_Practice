expense_name_list = []
amount_list = []
def add_expense():
    expense_name = input("Enter your expense name: ")
    if expense_name == "":
        print("Please enter a valid expense name")
        return
    amount = int(input("Enter your expense amount: "))
    if amount <= 0:
        print("Please enter a valid expense amount")
        return
    expense_name_list.append(expense_name)
    amount_list.append(amount)
    print("Expense added successfully!")
def remove_expense():
    if not expense_name_list:
        print("Expense list is empty")
        return
    expense_name_1 = input("Enter your expense name: ")
    if expense_name_1 not in expense_name_list:
        print("Please enter a valid expense name")
        return
    position = expense_name_list.index(expense_name_1)
    removed_amount = amount_list[position]
    expense_name_list.pop(position)
    amount_list.pop(position)
    print("Expense removed:", expense_name_1, "|", removed_amount)
def calculate_total():
    total = 0
    if not amount_list:
        print("Amount list is empty")
        return
    for i in amount_list:
        total += i
    print("Total is:", total)

def find_highest_expense():
    if not amount_list:
        print("No expenses found")
        return
    highest = amount_list[0]
    for i in amount_list:
        if i > highest:
            highest = i
    position = amount_list.index(highest)
    print("Highest is:", highest, "Name is:", expense_name_list[position])
def display_expenses():
    if not expense_name_list:
        print("No expenses found")
        return
    for i, j in zip(expense_name_list, amount_list):
        print("Name:", i, "|| Amount:", j)

def save_expenses():
    if not expense_name_list:
        print("No expenses to save")
        return
    with open("expenses.txt", "w") as file:
        for name, amount in zip(expense_name_list, amount_list):
            file.write(name + "," + str(amount) + "\n")
    print("Expenses saved successfully!")
while True:
    print("""
1. Add Expense
2. Remove Expense
3. Calculate Total Expenses
4. Find Highest Expense
5. Display All Expenses
6. Save Expenses
7. Exit
""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_expense()
    elif choice == 2:
        remove_expense()
    elif choice == 3:
        calculate_total()
    elif choice == 4:
        find_highest_expense()
    elif choice == 5:
        display_expenses()
    elif choice == 6:
        save_expenses()
    elif choice == 7:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice")