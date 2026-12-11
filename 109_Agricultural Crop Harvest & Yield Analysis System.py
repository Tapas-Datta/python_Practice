harvest_id_list = []
field_id_list = []
crop_name_list = []
land_area_list = []
quantity_list = []
yield_list = []
quality_grade_list = []
def add_harvest_record():
    harvest_id = input("Enter harvest ID: ")
    if harvest_id == "" or harvest_id in harvest_id_list:
        print("Enter harvest ID correctly blank is not accepted: ")
        return
    pass

    field_id = input("Enter field ID: ")
    if field_id == "":
        print("Enter field ID correctly blank is not accepted: ")
        return
    pass

    crop_name = input("Enter crop name: ")
    if crop_name == "":
        print("Enter crop name correctly blank is not accepted: ")
        return
    pass
    land_area = int(input("Enter land area: "))
    if land_area <= 0:
        print("Enter land area should be greater than 0: ")
        return
    pass

    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Enter quantity should be greater than 0: ")
        return
    pass

    yield_1 = (quantity / land_area )
    crop_name_list.append(crop_name)
    field_id_list.append(field_id)
    harvest_id_list.append(harvest_id)
    land_area_list.append(land_area)
    quantity_list.append(quantity)
    quality_grade_list.append("Not Graded")
    yield_list.append(yield_1)

def update_quality_grade():
    harvest_id = input("Enter harvest ID: ")
    if harvest_id == "" or harvest_id not in  harvest_id_list:
        print("Enter harvest ID correctly blank is not accepted: ")
        return
    else:
        quality = input("Enter quality grade: ")
        if quality not in ["A", "B", "C"]:
            print("Invalid quality grade")
            return
        position = harvest_id_list.index(harvest_id)
        quality_grade_list[position] = quality

def display_records():
    for harvest_id_1,field_id_1,name_1,land_1,quantity_1, yield_1,quality_grade_1 in zip (harvest_id_list ,field_id_list,crop_name_list,land_area_list,quantity_list,yield_list,quality_grade_list):
        print("harvest ID ",harvest_id_1,"field ID",field_id_1,"name",name_1,"Land",land_1,"Quantity",quantity_1,"yield",yield_1,"Quality Grade",quality_grade_1)

def calculate_total_harvest():
    if len(yield_list) <= 0 :
        print("Yield List Empty")
        return
    else:
        total_yield = sum(quantity_list)
        print("Total Yield List ",total_yield)

def calculate_average_yield():
    if len(yield_list) <= 0 :
        print("Yield List Empty")
        return
    else:
        total_quantity = sum(quantity_list)
        total_land_area = sum(land_area_list)
        average_yield = total_quantity / total_land_area
        print("Average Yield List ",average_yield)
i_list  =[]
def low_yield_fields():
    if len(yield_list) <= 0 :
        print("Yield List Empty")
        return
    else:
        for i in yield_list:
            if i<2000:
                i_list.append(i)
        print("Yield List ",i_list)

def highest_yield_field():
    highest_yield = max(yield_list)
    position = yield_list.index(highest_yield)
    id_2 = field_id_list[position]
    name_2 = crop_name_list[position]
    print("Highest Yield ",highest_yield)
    print("highest field ",id_2)
    print("highest Name ",name_2)
while True:
    print("""Welcome to Agricultural Crop Harvest Management System

    1. Add Harvest Record
    2. Update Quality Grade
    3. Display All Records
    4. Calculate Total Harvest
    5. Calculate Average Yield
    6. Display Low Yield Fields
    7. Find Highest Yield Field
    8. Exit """)
    choice = input("Enter choice: ")
    if choice == "1":
        add_harvest_record()
    elif choice == "2":
        update_quality_grade()
    elif choice == "3":
        display_records()
    elif choice == "4":
        calculate_total_harvest()
    elif choice == "5":
        calculate_average_yield()
    elif choice == "6":
        low_yield_fields()
    elif choice == "7":
        highest_yield_field()
    elif choice == "8":
        print("Bye")
        break
    else:
        print("Invalid Choice")


