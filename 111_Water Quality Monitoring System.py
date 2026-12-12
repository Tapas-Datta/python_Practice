# add_water_sample() – Sample ID, Water Location, pH Level, Dissolved Oxygen এবং Turbidity
sample_id_list  = []
water_location_list = []
ph_level_list = []
dissolved_oxygen_list = []
turbidity_list = []
status_list  = []
water_quality_list = []
def add_water_sample():
    sample_id = input("Enter sample id: ")
    if sample_id == "" or sample_id in sample_id_list:
        print("Sample ID cannot be empty")
        return
    pass
    water_location = input("Enter water location: ")
    if water_location == "" :
        print("Water location cannot be empty")
        return
    pass
    ph_level  = int(input("Enter ph level: "))
    if ph_level < 0 or ph_level > 14:
        print("Invalid ph level range is 0 to 14: ")
        return
    pass
    dissolved_oxygen = int(input("Enter dissolved oxygen: "))
    if dissolved_oxygen <= 0 :
        print("Invalid dissolved oxygen is 0")
        return
    pass
    turbidity = int(input("Enter turbidity: "))
    if turbidity < 0 :
        print("Invalid turbidity is 0")
        return
    pass
    if 6.5 <= ph_level <= 8.5 and dissolved_oxygen >= 5 and turbidity <= 5:
        water_quality_list.append("Safe")
    else:
        water_quality_list.append("Unsafe")
    sample_id_list.append(sample_id)
    water_location_list.append(water_location)
    ph_level_list.append(ph_level)
    dissolved_oxygen_list.append(dissolved_oxygen)
    turbidity_list.append(turbidity)
    status_list.append("pending")
def update_sample_status():
    sample_id = input("Enter sample id: ")
    if sample_id == "" or sample_id not in sample_id_list:
        print("Sample ID is not valid: ")
        return
    else:
        inspection_status = input("Enter inspection status: ")
        if inspection_status not in ["pending", "reviewed", "reported"]:
            print("Invalid inspection status")
            return
        else:
            position = sample_id_list.index(sample_id)
            status_list[position] = inspection_status
            print("Status list is successfully updated")

def display_records():
    print("Sample ID: ", sample_id_list)
    print("Water Location: ", water_location_list)
    print("Ph Level: ", ph_level_list)
    print("Dissolved Oxygen: ", dissolved_oxygen_list)
    print("Turbidity: ", turbidity_list)
    print("Water Quality: ", water_quality_list)
    print("Status: ", status_list)

def calculate_average_ph():
    if not ph_level_list:
        print("No sample records available")
        return
    average_ph = sum(ph_level_list) / len(ph_level_list)
    print("Average ph level: ", average_ph)
def count_unsafe_samples():
    print("Number of unsafe samples: ", water_quality_list.count("Unsafe"))
def display_unsafe_samples():
    for id_1, location, quality in zip(sample_id_list, water_location_list, water_quality_list):
        if quality == "Unsafe":
            print("Sample ID:", id_1, "|| Location:", location, "|| Quality:", quality)
def highest_turbidity_sample():
    high =max(turbidity_list)
    position = turbidity_liste.index(high)
    name  = sample_id_list[position]
    print("Highest turbidity sample: ", name)
    print("Highest turbidity sample: ", high)
while True:
    print("""Welcome to Water Quality Monitoring System

1. Add Water Sample
2. Update Sample Status
3. Display All Records
4. Calculate Average pH
5. Count Unsafe Samples
6. Display Unsafe Samples
7. Find Highest Turbidity Sample
8. Exit  """)
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_water_sample()
    elif choice == 2:
        update_sample_status()
    elif choice == 3:
        display_records()
    elif choice == 4:
        calculate_average_ph()
    elif choice == 5:
        count_unsafe_samples()
    elif choice == 6:
        display_unsafe_samples()
    elif choice == 7:
        highest_turbidity_sample()
    elif choice == 8:
        print("Thank you for using Water Quality Monitoring System")
        break
    else:
        print("Invalid Choice")

    



