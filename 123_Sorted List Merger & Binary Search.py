a_list  =[]
b_list =[]
def add_number():
    user_choice = input("Enter do you want to add the a_list or b_list: ")
    if user_choice == "a":
        number=(int(input("Enter a number: ")))
        a_list.append(number)
        for i in range(len(a_list)):
            for j in range(i+1,len(a_list)):
                if a_list[i]>a_list[j]:
                    a_list[i],a_list[j] = a_list[j],a_list[i]
    elif user_choice == "b":
        number=(int(input("Enter a number: ")))
        b_list.append(number)
        for i in range(len(b_list)):
            for j in range(i+1,len(b_list)):
                if b_list[i]>b_list[j]:

                    b_list[i],b_list[j] = b_list[j],b_list[i]
new_list = []
def merge_sorted_lists():
    for i in range(len(a_list)):
        new_list.append(a_list[i])
    for j in range(len(b_list)):
        new_list.append(b_list[j])
    for k in range(len(new_list)):
        for m in range(len(new_list)):
            if new_list[k] < new_list[m]:
                new_list[k],new_list[m] = new_list[m],new_list[k]
    print("Merged List:", new_list)

def binary_search():
    global new_list
    search = int(input("Enter a number: "))
    if search  not in   new_list:
        new_list.append(search)
        print("Not Found")
    else:
        position = new_list.index(search)
        print("Found: ","Index is: ", new_list[position])
def find_median():
    global new_list
    count = 0
    for k in range(len(new_list)):
        count += 1
    if count % 2 == 0:
        median =((new_list[count // 2] + new_list[count // 2 - 1]) / 2 )
        print("Median is: ", median )
    else:
        median = new_list[count // 2]
        print("Median is: ", median )

def display_lists():
    print("a Lists: ",a_list)
    print("b  Lists: ",b_list)
    print("sorted Lists: ",new_list)
while True:
    print("""1. Add Number to List A or B
2. Binary Search
3 Find Median
4. Display Lists
5. Exit""")
    user_choice_1 = int(input("Enter your choice: "))
    if user_choice_1 == 1:
        add_number()
    elif user_choice_1 == 2:
        binary_search()
    elif user_choice_1 == 3:
        find_median()
    elif user_choice_1 == 4:
        display_lists()
    elif user_choice_1 == 5:
        break
    else:
        print("Invalid choice")




    