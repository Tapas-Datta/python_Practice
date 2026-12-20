import random
word_list = ["PYTHON", "COMPUTER", "PROGRAMMING", "HANGMAN", "DEVELOPER", "DATABASE", "ALGORITHM", "KEYBOARD"]
total_games = 0
wins = 0
losses = 0
def start_game():
    global total_games, wins, losses
    word = random.choice(word_list)
    guessed_letters = []
    lives = 6
    total_games += 1
    print("\nNew Game Started!")
    while lives > 0:
        display_game(word, guessed_letters, lives)
        if check_winner(word, guessed_letters):
            print("Congratulations! You Win!")
            wins += 1
            return
        letter = guess_letter(guessed_letters)
        if letter is None:
            continue
        if letter in word:
            print("Correct Guess!")
        else:
            lives -= 1
            print("Wrong Guess!")
        if check_winner(word, guessed_letters):
            display_game(word, guessed_letters, lives)
            print("Congratulations! You Win!")
            wins += 1
            return
    print("\nGame Over!")
    print("The secret word was:", word)
    losses += 1
def guess_letter(guessed_letters):
    guess = input("Guess a letter: ").strip().upper()
    if len(guess) != 1 or guess not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        print("Invalid input! Enter only one alphabet letter.")
        return None
    if guess in guessed_letters:
        print("You already guessed this letter!")
        return None
    guessed_letters.append(guess)
    return guess
def check_winner(word, guessed_letters):
    for letter in word:
        if letter not in guessed_letters:
            return False
    return True
def display_game(word, guessed_letters, lives):
    display_word = []
    for letter in word:
        if letter in guessed_letters:
            display_word.append(letter)
        else:
            display_word.append("_")
    print("\nWord:", " ".join(display_word))
    print("Guessed Letters:", guessed_letters)
    print("Lives Remaining:", lives)
def display_score():
    if total_games == 0:
        print("No games played yet.")
        return
    win_rate = (wins / total_games) * 100
    print("\nGame Statistics")
    print("Total Games:", total_games)
    print("Wins:", wins)
    print("Losses:", losses)
    print("Win Rate:", round(win_rate, 2), "%")
while True:
    print("""
1. Start New Game
2. Display Score
3. Exit
""")
    choice = input("Enter your choice: ").strip()
    if choice == "1":
        start_game()
    elif choice == "2":
        display_score()
    elif choice == "3":
        print("Thank you for playing Hangman!")
        break
    else:
        print("Invalid choice. Please try again.")