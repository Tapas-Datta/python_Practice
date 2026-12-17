player_name_list = []
goals_list = []
assists_list = []
def add_player():
    player_name= input("Enter player name: ")
    if player_name == "" or player_name in player_name_list:
        print("player name is invalid")
        return
    pass
    goals = int(input("Enter number of goals: "))
    if goals < 0 :
        print("number of goals can not be negative")
        return
    pass
    assists = int(input("Enter number of assists: "))
    if assists < 0 :
        print("number of assists can not be negative")
        return
    assists_list.append(assists)
    player_name_list.append(player_name)
    goals_list.append(goals)
def calculate_total_goals():
    if not goals_list:
        print("No goals")
        return
    total_goals = 0
    for i in goals_list:
        total_goals += i
    print("Total goals: ", total_goals)
def find_top_scorer():
    if not goals_list:
        print("No goals")
        return
    highest = goals_list[0]
    for j in goals_list:
        if j > highest:
            highest = j
    position = goals_list.index(highest)
    score_name = player_name_list[position]
    print("Top scorer: ", score_name)
def find_best_playmaker():
    if not goals_list:
        print("No goals")
        return
    highest = goals_list[0]
    for k in goals_list:
        if k > highest:
            highest = k
    position_1 = assists_list.index(highest)
    score_name_1 = player_name_list[position_1]
    print("best_playmaker name: ", score_name_1,"his assists: ", highest)

def analyze_players():
    count = 0
    count_1 = 0
    if not goals_list:
        print("No goals")
        return
    else:
        for m in goals_list:
            if m >= 2:
                count += 1
            elif m < 2:
                count_1 += 1
        print("Goals more than or equal two: ", count)
        print("Goals less than two: ",count_1)
def display_statistics():
    for name,goals,assists in zip(player_name_list,goals_list,assists_list):
        print("player name: ",name,"|| goals: ",goals,"|| assists: ",assists)
while True:
    print("""1. Add Player
2. Calculate Total Goals
3. Find Top Scorer
4. Find Best Playmaker
5. Analyze Players
6. Display Statistics
7. Exit""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_player()
    elif user_choice == 2:
        calculate_total_goals()
    elif user_choice == 3:
        find_top_scorer()
    elif user_choice == 4:
        find_best_playmaker()
    elif user_choice == 5:
        analyze_players()
    elif user_choice == 6:
        display_statistics()
    elif user_choice == 7:
        print("Bye")
        break
    else:
        print("Invalid choice")



