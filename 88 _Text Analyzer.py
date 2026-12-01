computer_word = "python"
attempt = 0
user_list = []

while attempt < 6:
    display = ""

    for letter in computer_word:
        if letter in user_list:
            display += letter + " "
        else:
            display += "_ "

    print("Word:", display)

    if all(letter in user_list for letter in computer_word):
        print("You Win!")
        break

    user = input("Enter a letter: ").lower()

    if user in user_list:
        print("Already guessed!")
        continue

    if user in computer_word:
        print("Correct!")
        user_list.append(user)
    else:
        print("Wrong!")
        attempt += 1

    print("Attempts left:", 6 - attempt)

else:
    print("Game Over!")
    print("Correct word:", computer_word)