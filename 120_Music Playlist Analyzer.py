song_name_list  = []
duration_list = []
def add_song():
    name  = input("Enter the song name: ")
    if name == "" or name  in song_name_list:
        print("Song not found")
        return
    else:
        pass
    duration = int(input("Enter the song duration: "))
    if duration <= 0 :
        print("Song duration is negative")
        return
    duration_list.append(duration)
    song_name_list.append(name)
def remove_song():
    global song_name_list, duration_list
    name = input("Enter the song name: ")
    if name not in song_name_list:
        print("Song not found")
    else:
        position = song_name_list.index(name)
        song_name_list.pop(position)
        duration_list.pop(position)
        print("Song removed")

def calculate_total_duration():
    total_duration = 0
    if not duration_list:
        print("Playlist is empty")
        return
    for i in duration_list:
        total_duration += i
    print("Total duration: ", total_duration)

def find_longest_song():
    global song_name_list, duration_list
    if not duration_list:
        print("Playlist is empty")
        return
    high = duration_list[0]
    position = 0
    for i in range(len(duration_list)):
        if duration_list[i] > high:
            high = duration_list[i]
            position = i
    print("Song name is:", song_name_list[position], "Duration:", duration_list[position])

def analyze_playlist():
    minutes_list = []
    global song_name_list, duration_list
    count = 0
    count_1 = 0
    if not duration_list:
        print("Playlist is empty")
        return
    for l in range(len(duration_list)):
        minutes = duration_list[l] / 60
        minutes_list.append(minutes)
    for m in minutes_list:
        if m > 3:
            count += 1
        elif m <= 3:
            count_1 += 1
    print("more than 3 minutes song", count)
    print("less than or  3 minutes song", count_1)
while True:
    print("""1. Add Song
2. Remove Song
3. Calculate Total Duration
4. Find Longest Song
5. Analyze Playlist
6. Display Playlist
7. Exit""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_song()
    elif user_choice == 2:
        remove_song()
    elif user_choice == 3:
        calculate_total_duration()
    elif user_choice == 4:
        find_longest_song()
    elif user_choice == 5:
        analyze_playlist()
    elif user_choice == 6:
        for name, duration in zip(song_name_list, duration_list):
            print("Song:", name, "Duration:", duration)
    elif user_choice == 7:
        print("Bye")
        break
    else:
        print("Invalid choice")
        


    