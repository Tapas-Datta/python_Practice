patient_name_list = []
appointment_id_list = []
doctor_name_list = []
appointment_fees_list = []
appointment_status_list = []
def add_appointment():
    patient_name = input("Enter patient name: ")
    if patient_name == "":
        print("patient name cannot be empty")
        return
    pass
    appointment_id = input("Enter appointment name: ")
    if appointment_id == "":
        print("appointment id cannot be empty")
        return
    if appointment_id in appointment_id_list:
        print("appointment id is already taken")
        return
    pass
    doctor_name = input("Enter doctor name: ")
    if doctor_name == "":
        print("doctor name cannot be empty")
        return
    pass
    appointment_fees = int(input("Enter appointment fees: "))
    if appointment_fees <= 0:
        print("appointment fees cannot be negative")
        return
    patient_name_list.append(patient_name)
    appointment_id_list.append(appointment_id)
    doctor_name_list.append(doctor_name)    
    appointment_fees_list.append(appointment_fees)
    appointment_status_list.append("Pending")

def update_appointment():
    appointment_id = input("Enter appointment id: ")
    if appointment_id not in appointment_id_list:
        print("appointment id is not valid")
        return
    appointment_status = input("Enter appointment status: ")
    if appointment_status not in ["Pending" ,"Confirmed","Completed" ,"Cancelled"]:
        print("appointment id is not valid")
        return
    else:
        position = appointment_id_list.index(appointment_id)
        appointment_status_list[position] = appointment_status
def display_records():
    if not patient_name_list:
        print("patient name list is empty")
        return
    if not appointment_id_list:
        print("appointment id list is empty")
        return
    if not doctor_name_list:
        print("doctor name list is empty")
        return
    print("patient name list:",patient_name_list)
    print("appointment id list:",appointment_id_list)
    print("doctor name list:",doctor_name_list)
    print("appointment fees list:",appointment_fees_list)
    print("appointment status list:",appointment_status_list)

def calculate_total_fees():
    if not appointment_fees_list:
        print("No appointment records available")
        return
    else:
        total_fees = 0
        for fees in appointment_fees_list:
            total_fees += fees
    print("total fees is :",total_fees)

def count_appointments():
    print("Total number of appointments: ",len(appointment_id_list))

def pending_appointments():
    for status ,name  in zip ( appointment_status_list, patient_name_list ):
        if status == "Pending":
            print("Patient Name : ",name,"||status is:",status)

def highest_fee_appointment():
    if not appointment_fees_list:
        print("No appointment records available")
        return
    high = appointment_fees_list[0]
    for fee in appointment_fees_list:
        if fee > high:
            high = fee
    print("highest fee is :",high)

while True:
    print("""Welcome to Hospital Appointment Management System

    1. Add Appointment
    2. Update Appointment Status
    3. Display All Records
    4. Calculate Total Fees
    5. Count Appointments
    6. Display Pending Appointments
    7. Find Highest Fee Appointment
    8. Exit""")
    choice = input("Enter choice: ")
    if choice == "1":
        add_appointment()
    elif choice == "2":
        update_appointment()
    elif choice == "3":
        display_records()
    elif choice == "4":
        calculate_total_fees()
    elif choice == "5":
        count_appointments()
    elif choice == "6":
        pending_appointments()
    elif choice == "7":
        highest_fee_appointment()
    elif choice == "8":
        exit()
    else:
        print("Invalid Choice")
        