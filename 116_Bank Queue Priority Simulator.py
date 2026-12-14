customer_id_list = []
priority_list = []
def add_customer():
    customer_id = input("Enter customer id: ")
    if customer_id in customer_id_list or customer_id == "":
        print("customer id is invalid")
        return
    pass
    priority = int(input("Enter priority: "))
    if priority < 1 or priority > 5:
        print("Priority must be between 0 and 5")
        return
    priority_list.append(priority)
    customer_id_list.append(customer_id)
served_customer_list = []
served_priority_list = []
def serve_customer():
    global customer_id_list, priority_list,served_customer_list ,served_priority_list
    if not priority_list:
        print("No customers in queue")
        return
    high = priority_list[0]
    for i in range(len(priority_list)):
        if priority_list[i] > high:
            high = priority_list[i]
            position = i
    served_customer_list.append(customer_id_list[position])
    served_priority_list.append(priority_list[position])
    customer_id_list.pop(position)
    priority_list.pop(position)
    print("Customer serve is:", served_customer_list)
    print("priority is:", served_priority_list)
def display_queue():
    global customer_id_list ,priority_list
    for name, list_1 in zip(customer_id_list, priority_list):
        print("Customer ID:", name, "Priority:", list_1)

def show_service_summary():
    print("total customer service left is:",len(served_customer_list))
    print("total customer service id is: ",served_customer_list)
while True:
    print("1. Add customer ")
    print("2. serve customer ")
    print("3. display customer ")
    print("4. service summary ")
    print("5.exit")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_customer()
    elif user_choice == 2:
        serve_customer()
    elif user_choice == 3:
        display_queue()
    elif user_choice == 4:
        show_service_summary()
    elif user_choice == 5:
        print("bye")
        break
    else:
        print("invalid choice")


