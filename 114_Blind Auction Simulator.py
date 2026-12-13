name_list = []
bid_list = []
auction_closed = False
def place_bid():
    if auction_closed:
        print("Auction is already closed!")
        return
    name = input("Enter your name: ")
    if name in name_list or name == "":
        print("Invalid name, check again!!")
        return
    bid = int(input("Enter your bid: "))
    if bid <= 0:
        print("Invalid bid!!!")
        return
    name_list.append(name)
    bid_list.append(bid)
    print("Bid successfully placed")
def close_auction():
    global auction_closed
    if auction_closed:
        print("Auction is already closed!")
        return
    if len(bid_list) == 0:
        print("No bids available")
        return
    high = max(bid_list)

    print("Auction Winner(s):")

    for name, bid in zip(name_list, bid_list):
        if bid == high:
            print("Winner:", name, "Bid:", bid)
    auction_closed = True
    print("Auction successfully closed")
def show_ranking():
    if len(bid_list) == 0:
        print("No bids available")
        return
    bid_ranking = sorted(bid_list, reverse=True)
    print("Bid Ranking:")
    for position, bid in enumerate(bid_ranking, start=1):
        for name, amount in zip(name_list, bid_list):
            if bid == amount:
                print(position, name, amount)
                break
def show_second_highest():
    if len(bid_list) < 2:
        print("Second highest bid is not available")
        return
    unique_bids = sorted(set(bid_list), reverse=True)
    if len(unique_bids) < 2:
        print("No second highest bid available")
        return
    second_high = unique_bids[1]
    print("Second Highest Bid:")
    for name, bid in zip(name_list, bid_list):
        if bid == second_high:
            print("Bidder:", name, "Amount:", bid)
while True:
    print("""
Welcome to Blind Auction Simulator

1. Place Bid
2. Close Auction
3. Show Ranking
4. Show Second Highest Bid
5. Exit
""")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        place_bid()
    elif choice == 2:
        close_auction()
    elif choice == 3:
        show_ranking()
    elif choice == 4:
        show_second_highest()
    elif choice == 5:
        print("Thank you for using Blind Auction Simulator")
        break
    else:
        print("Invalid Choice")