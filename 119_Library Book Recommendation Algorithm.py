book_list = []
genre_list = []
def add_book():
    book_name = input("Enter book name: ")
    if book_name == "" or book_name in book_list:
        print("Book does already exist")
        return
    genre = input("Enter genre: ").lower()
    if genre not in ["fiction", "science", "history", "technology", "mystery"]:
        print("Genre does not exist")
        return
    book_list.append(book_name)
    genre_list.append(genre)
preferred_genre_list = []
def add_reader_preference():
    preferred_genre = input("Enter preferred genre: ").lower()
    if preferred_genre not in ["fiction", "science", "history", "technology", "mystery"]:
        print("Invalid genre")
        return
    preferred_genre_list.clear()
    preferred_genre_list.append(preferred_genre)
def recommend_books():
    if not preferred_genre_list:
        print("Please add reader preference first")
        return
    found = False
    for book, genre in zip(book_list, genre_list):
        if genre == preferred_genre_list[0]:
            print("Recommended Book:", book)
            found = True
    if not found:
        print("No matching books found")
def find_popular_genre():
    genre_count = []
    for genre in genre_list:
        count = 0
        for item in genre_list:
            if item == genre:
                count += 1
        genre_count.append(count)
    if not genre_list:
        print("No books available")
        return
    highest = genre_count[0]
    position = 0
    for i in range(len(genre_count)):
        if genre_count[i] > highest:
            highest = genre_count[i]
            position = i
    print("Popular Genre:", genre_list[position])
    print("Total Books:", highest)
def display_books():
    if not book_list:
        print("No books available")
        return
    for book, genre in zip(book_list, genre_list):
        print("Book:", book, "Genre:", genre)
while True:
    print("""1. Add Book
2. Add Reader Preference
3. Recommend Books
4. Find Popular Genre
5. Display Books
6. Exit""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_book()
    elif user_choice == 2:
        add_reader_preference()
    elif user_choice == 3:
        recommend_books()
    elif user_choice == 4:
        find_popular_genre()
    elif user_choice == 5:
        display_books()
    elif user_choice == 6:
        print("Thank you for using this program")
        break
    else:
        print("Invalid choice")
