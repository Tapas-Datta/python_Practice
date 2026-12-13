blocked_cells = [(1, 1), (2, 3), (3, 2)]
current_row = 0
current_col = 0
row_history = [0]
col_history = [0]
step_count = 0
def move_robot():
    global current_row, current_col, step_count
    new_row = current_row
    new_col = current_col
    direction = input("Enter direction (U/D/L/R): ").upper()
    if direction == "U":
        new_row -= 1
    elif direction == "D":
        new_row += 1
    elif direction == "L":
        new_col -= 1
    elif direction == "R":
        new_col += 1
    else:
        print("Invalid direction")
        return

    if new_row > 4 or new_row < 0 or new_col > 4 or new_col < 0:
        print("Out of grids")
        return
    if (new_row, new_col) in blocked_cells:
        print("This cell is blocked")
        return
    current_row = new_row
    current_col = new_col
    row_history.append(new_row)
    col_history.append(new_col)
    step_count += 1
    print("Robot moved successfully")
def display_position():
    print("Current Position:", (current_row, current_col))
def show_movement_history():
    for r, c in zip(row_history, col_history):
        print(r, c)
    print("Total movement history:", step_count)
def calculate_distance():
    distance = abs(current_row - 0) + abs(current_col - 0)
    print("Manhattan Distance:", distance)
while True:
    print("""
Welcome to Robot Grid Navigation Simulator

1. Move Robot
2. Display Position
3. Movement History
4. Calculate Distance
5. Exit
""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        move_robot()
    elif choice == 2:
        display_position()
    elif choice == 3:
        show_movement_history()
    elif choice == 4:
        calculate_distance()
    elif choice == 5:
        print("Thank you for using Robot Grid Navigation Simulator")
        break
    else:
        print("Invalid Choice")