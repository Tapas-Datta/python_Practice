board = [" " for i in range(9)]
total_games = 0
wins = 0
losses = 0
draws = 0
winning_combinations = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],
    [0, 3, 6], [1, 4, 7], [2, 5, 8],
    [0, 4, 8], [2, 4, 6]
]
def display_board():
    for i in range(0, 9, 3):
        row = []
        for j in range(i, i + 3):
            if board[j] == " ":
                row.append(str(j + 1))
            else:
                row.append(board[j])
        print(" | ".join(row))
        if i < 6:
            print("---------")
def check_winner():
    for combination in winning_combinations:
        a, b, c = combination
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    if " " not in board:
        return "Draw"
    return None
def minimax(is_maximizing, depth):
    result = check_winner()
    if result == "X":
        return 10 - depth
    if result == "O":
        return depth - 10
    if result == "Draw":
        return 0
    if is_maximizing:
        best_score = -1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(False, depth + 1)
                board[i] = " "
                if score > best_score:
                    best_score = score
        return best_score
    else:
        best_score = 1000
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(True, depth + 1)
                board[i] = " "
                if score < best_score:
                    best_score = score
        return best_score
def computer_move():
    best_score = 1000
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(True, 0)
            board[i] = " "
            if score < best_score:
                best_score = score
                best_move = i
    if best_move is not None:
        board[best_move] = "O"
        print("Computer selected position:", best_move + 1)
def human_move():
    while True:
        try:
            position = int(input("Enter your position (1-9): "))
            if position < 1 or position > 9:
                print("Choose a number between 1 and 9.")
            elif board[position - 1] != " ":
                print("This position is already occupied.")
            else:
                board[position - 1] = "X"
                break
        except ValueError:
            print("Please enter a valid number.")
def start_game():
    global total_games, wins, losses, draws, board
    board = [" " for i in range(9)]
    print("\nNew Game Started!")
    print("You are X | Computer is O")
    while True:
        display_board()
        human_move()
        result = check_winner()
        if result is not None:
            break
        computer_move()
        result = check_winner()
        if result is not None:
            break
    display_board()
    total_games += 1
    if result == "X":
        print("Congratulations! You Won!")
        wins += 1
    elif result == "O":
        print("Computer Won! Better luck next time.")
        losses += 1
    else:
        print("The Game is a Draw!")
        draws += 1
def display_score():
    print("\nGame Statistics")
    print("Total Games:", total_games)
    print("Wins:", wins)
    print("Losses:", losses)
    print("Draws:", draws)
    if total_games > 0:
        print("Win Rate:", round(wins / total_games * 100, 2), "%")
while True:
    print("""
1. Start New Game
2. Display Score
3. Exit
""")
    choice = input("Enter your choice: ")
    if choice == "1":
        start_game()
    elif choice == "2":
        display_score()
    elif choice == "3":
        print("Thank you for playing!")
        break
    else:
        print("Invalid choice.")