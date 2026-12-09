device_name_list = []
device_ip_address_list = []
response_time_ms_list = []
device_status_list = []

def add_device():
    device_name = input("Please enter your device name: ")
    if device_name == "":
        print("name can not be empty")
        return
    pass
    device_ip_address = input("Please enter your device IP address: ")
    if device_ip_address == "":
        print("IP address can not be empty")
        return
    if device_ip_address not in device_ip_address_list:
        pass
    else:
        print("Device IP address already exists")
        return
    response_time_ms = int(input("Please enter your response time in milliseconds: "))
    if response_time_ms <= 0:
        print("Response time in milliseconds cannot be less than 0")
        return
    else:
        response_time_ms_list.append(response_time_ms)
    device_name_list.append(device_name)
    device_ip_address_list.append(device_ip_address)
    device_status_list.append("online")

def update_device_status():
    device_ip_address = input("Please enter your device IP address: ")
    if device_ip_address not in device_ip_address_list:
        print("Device IP address does not exist")
        return
    else:
        status_1 = input("Please enter your device status: ")
        if status_1 not in ["online", "offline", "Maintenance"]:
            print("Device status is not valid")
            return
        else:

            position = device_ip_address_list.index(device_ip_address)
            device_status_list[position] = status_1
            print("Device status updated successfully",status_1)

def display_records():
    for name ,address ,time ,status in zip(device_name_list, device_ip_address_list, response_time_ms_list, device_status_list):
        print('Device Name : ',name,"|| IP Address : ",address, "Response time : ",time,"|| Status : ",status)

def calculate_average_response_time():
    if not response_time_ms_list:
        print("No device records available")
        return
    total_response_time = 0
    for i in response_time_ms_list:
        total_response_time += i
    average_response_time = total_response_time / len(device_status_list)
    print("Average Response Time : ",average_response_time)
def count_devices():
    print("Total device is: ", len(device_name_list))

def slow_devices():
    if not response_time_ms_list:
        print("No device records available")
        return
    for slow ,device_name  in zip( response_time_ms_list, device_name_list ):
        if slow > 100:
            print("Device Name : ",device_name,"slow time : ",slow)

def fastest_device():
    high = min(response_time_ms_list)
    name_1 = response_time_ms_list.index(high)
    name_2 = device_name_list[name_1]
    name_3_response = response_time_ms_list[name_1]
    print("Name is",name_2,"Response time is",name_3_response)
while True:
    print("Welcome to Network Device Monitoring System")
    print("1. Add a device")
    print("2. Update device status")
    print("3. Display all records")
    print("4. Calculate average response time")
    print("5. Count devices")
    print("6. Display slow devices")
    print("7. Find fastest device")
    print("8. Exit")
    choice = input("Please enter your choice: ")
    if choice == "1":
        add_device()
    elif choice == "2":
        update_device_status()
    elif choice == "3":
        display_records()
    elif choice == "4":
        calculate_average_response_time()
    elif choice == "5":
        count_devices()
    elif choice == "6":
        slow_devices()
    elif choice == "7":
        fastest_device()
    elif choice == "8":
        print("Bye")
        break
    else:
        print("Please enter your choice")
        






