medicine_name_list = []
medicine_id_list = []
stock_quantity_list = []
def add_medicine():
    name = input("Please enter your medicine name")
    pass
    id = int(input("please enter your medicine ID"))
    if id not in medicine_id_list:
        medicine_id_list.append(id)
    else:
        print("medicine ID already exists")
        return
    quantity = int(input("Please enter your medicine quantity"))
    if quantity <= 0:
        print("Stock cannot be less than or equal to zero")
        return
    else:
        stock_quantity_list.append(quantity)
    medicine_name_list.append(name)
    return medicine_name_list, medicine_id_list, stock_quantity_list
def sell_medicine():
    id = int(input("Please enter your medicine ID: "))
    if id not in medicine_id_list:
        print("Medicine ID does not exist")
        return
    else:
        sell_quantity = int(input("Please enter your medicine quantity: "))
        position = medicine_id_list.index(id)

        if sell_quantity <= 0:
            print("Sell quantity must be greater than zero")
            return

        if sell_quantity <= stock_quantity_list[position]:
            stock_quantity_list[position] -= sell_quantity
            print("Stock quantity left:", stock_quantity_list[position])
        else:
            print("Not enough stock available")
    return stock_quantity_list
        
def display_records():
    print("Stock quantity : ", stock_quantity_list)
    print("medicine ID : ", medicine_id_list)
    print("medicine name : ", medicine_name_list)

def calculate_total_stock():
    total_stock = 0
    for quantity in stock_quantity_list:
        total_stock += quantity
    print("Total stock is: ", total_stock)

def low_stock_medicines():
    for name, i in zip(medicine_name_list, stock_quantity_list):
        if i <= 10:
            print("Name is", name ,"|| stock quantity",i)

def high_stock_medicines():
    if not stock_quantity_list:
        print("No medicine records available")
        return
    j = max(stock_quantity_list)
    for name, i in zip(medicine_name_list, stock_quantity_list):
        if i == j:
            print("Name is", name, "|| stock quantity", i)

def count_medicines():
    print("Total stock is: ", len(stock_quantity_list))

while True:
    print("1. Add medicine")
    print("2.sell medicine")
    print("3. Display medicines")
    print("4. Calculate total stock")
    print("5. Low stock medicines")
    print("6. High stock medicines")
    print("7.count medicines")
    print("0. Exit")
    choice = int(input("Please enter your choice"))
    if choice == 1:
        add_medicine()
    elif choice == 2:
        sell_medicine()
    elif choice == 3:
        display_records()
    elif choice == 4:
        calculate_total_stock()
    elif choice == 5:
        low_stock_medicines()
    elif choice == 6:
        high_stock_medicines()
    elif choice == 7:
        count_medicines()
    elif choice == 0:
        print("Bye")
        break
    else:
        print("Please enter a valid choice")
