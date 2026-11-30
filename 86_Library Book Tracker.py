user = int(input("Enter how many book record you want to input: "))
author_list = []
title_list = []
number_of_copies_list = []
count_1 = 0

for i in range(user):
    author = input("Enter your author name: ")
    title = input("Enter your book title: ")
    number_of_copies = int(input("Enter your number of copies: "))
    if title in title_list:
        position = title_list.index(title)
        number_of_copies_list[position] += number_of_copies
    else:
        title_list.append(title)
        author_list.append(author)
        number_of_copies_list.append(number_of_copies)
    if title in title_list:
        position = title_list.index(title)
        if number_of_copies_list[position] > 0:
            borrow_title = input("Enter book title to borrow: ")
            borrow_quantity = int(input("Enter how many copies to borrow: "))

            if borrow_title in title_list:
                position = title_list.index(borrow_title)

                if number_of_copies_list[position] >= borrow_quantity:
                    number_of_copies_list[position] -= borrow_quantity
                    count_1 += 1
                else:
                    print("Not enough copies")
            else:
                print("Book not found")
        else:
            print("Unavailable")

highest = max(number_of_copies_list)
position = number_of_copies_list.index(highest)
hig_book = title_list[position]

lowest = min(number_of_copies_list)
position_1 = number_of_copies_list.index(lowest)
low_book = title_list[position_1]

print("Total different books:", len(title_list))
print("Total Copies:", sum(number_of_copies_list))
print("Available books titles:", title_list)
print("Available book authors:", author_list)
print("Total successful borrow books:", count_1)
print("Highest book title:", highest, hig_book)
print("Lowest book title:", lowest, low_book)