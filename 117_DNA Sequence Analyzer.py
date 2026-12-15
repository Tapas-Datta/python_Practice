sequence_list  = []
def add_sequence():
    sequence = input("Enter your sequence: ")
    if sequence == "" or any(base not in "ATGC" for base in sequence.upper()):
        print("Please enter a valid sequence.")
        return
    sequence_list.append(sequence.upper())
    return sequence_list
a_count = 0
t_count = 0
g_count = 0
c_count = 0
def count_bases():
    global sequence_list ,a_count,t_count,g_count,c_count
    a_count = 0
    t_count = 0
    g_count = 0
    c_count = 0
    for sequence in sequence_list:
        for item in sequence:
            if item == "A":
                a_count += 1
                print("A count is: ", a_count)
            elif item == "T":
                t_count += 1
                print("T count is: ", t_count)
            elif item == "G":
                g_count += 1
                print("G count is: ", g_count)
            elif item == "C":
                c_count += 1
                print("C count is: ", c_count)
    return a_count,t_count,g_count,c_count

def calculate_gc_content():
    global sequence_list ,a_count,t_count,g_count,c_count
    gc_percentage =  ((g_count + c_count) / (a_count + t_count + g_count + c_count) * 100)
    print("The GC percentage is: ",gc_percentage)
    return gc_percentage
longest_count  = 1
current_count = 1
longest_base = ""
def find_longest_run():
    global sequence_list,longest_base,longest_count,current_count
    longest_base = ""
    for sequence in sequence_list:
        if longest_count == 0:
            longest_count = 1
        current_count = 1
        for i in range(1, len(sequence)):
            if sequence[i] == sequence[i - 1]:
                current_count += 1
            else:
                current_count = 1
            if current_count > longest_count:
                longest_count = current_count
                longest_base = sequence[i]
                print("The longest run is: ",longest_base)
                print("The longest count is: ",longest_count)
    return longest_base,longest_count
def display_sequence():
    global longest_base,longest_count
    print("The sequence is: ",sequence_list)
    print("The Total A is: ",a_count)
    print("The Total T is: ",t_count)
    print("The Total G is: ",g_count)
    print("The Total C is: ",c_count)
    print("GC percentage is: ",calculate_gc_content())
    print("Longest count is:",longest_count)
    print("Longest base is: ",longest_base)
while True:
    print("""1. Add DNA Sequence
2. Count Bases
3. Calculate GC Content
4. Find Longest Run
5. Display Sequence
6. Exit""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_sequence()
    elif user_choice == 2:
        count_bases()
    elif user_choice == 3:
        calculate_gc_content()
    elif user_choice == 4:
        find_longest_run()
    elif user_choice == 5:
        display_sequence()
    elif user_choice == 6:
        print("Thank you for using this program")
        break
    else:
        print("Please enter a valid choice.")
        


    
             

        