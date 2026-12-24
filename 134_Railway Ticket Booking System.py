available_seat_list = list(range(1, 21))
booked_seat_list = []
ticket_price_list = []
passenger_name_list = []
def display_seats():
    print("Booked seats:", booked_seat_list)
    print("Available seats:", available_seat_list)

def book_ticket():
    name = input("Enter your name: ")
    if name == "" or name in passenger_name_list:
        print("Please enter a valid name.")
        return
    seat_number = int(input("Enter seat number: "))
    if seat_number not in available_seat_list:
        print("Please enter a valid or available seat number.")
        return
    available_seat_list.remove(seat_number)
    passenger_name_list.append(name)
    booked_seat_list.append(seat_number)
    ticket_price_list.append(25)
    print("Ticket booked successfully!")
def cancel_ticket():
    name = input("Enter your name: ")
    if not passenger_name_list or name not in passenger_name_list:
        print("Please enter a valid name.")
        return
    position = passenger_name_list.index(name)
    seat_number = booked_seat_list[position]
    ticket_price_list.pop(position)
    booked_seat_list.pop(position)
    passenger_name_list.pop(position)
    available_seat_list.append(seat_number)
    available_seat_list.sort()
    print("Ticket canceled!")

def search_ticket():
    name = input("Enter your name: ")
    if not passenger_name_list or name not in passenger_name_list:
        print("Please enter a valid name.")
        return
    position = passenger_name_list.index(name)
    print("Price is:", ticket_price_list[position])
    print("Ticket found! Seat number is:", booked_seat_list[position])

def count_available_seats():
    total = 0
    for i in available_seat_list:
        total += 1
    print("Total available seats:", total)

def display_bookings():
    if not passenger_name_list:
        print("No bookings found.")
        return
    for i, j, k in zip(booked_seat_list, ticket_price_list, passenger_name_list):
        print("Name:", k, "Seat number:", i, "Ticket price:", j)

while True:
    print("""
1. Display Seats
2. Book Ticket
3. Cancel Ticket
4. Search Ticket
5. Count Available Seats
6. Display All Bookings
7. Exit
""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        display_seats()
    elif choice == 2:
        book_ticket()
    elif choice == 3:
        cancel_ticket()
    elif choice == 4:
        search_ticket()
    elif choice == 5:
        count_available_seats()
    elif choice == 6:
        display_bookings()
    elif choice == 7:
        print("Bye!")
        break
    else:
        print("Please enter a valid choice.")