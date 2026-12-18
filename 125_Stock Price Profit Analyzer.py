stock_price_list = []
def add_stock_price():
    stock_price = int(input("Enter stock price: "))
    if stock_price <= 0:
        print("Invalid choice")
        return
    else:
        stock_price_list.append(stock_price)
def find_maximum_profit():
    low = stock_price_list[0]
    profit = 0

    for i in range(1, len(stock_price_list)):
        current_profit = stock_price_list[i] - low
        if current_profit > profit:
            profit = current_profit
        if stock_price_list[i] < low:
            low = stock_price_list[i]
    print("The maximum profit is:", profit)
def find_minimum_loss():
    high = stock_price_list[0]
    minimum_loss = 0
    for i in range(1, len(stock_price_list)):
        current_loss = high - stock_price_list[i]
        if current_loss > minimum_loss:
            minimum_loss = current_loss
        if stock_price_list[i] > high:
            high = stock_price_list[i]
    print("The maximum loss is:", minimum_loss)
def find_best_buy_sell_days():
    if len(stock_price_list) < 2:
        print("At least 2 days required")
        return
    max_profit = 0
    buy_day = 0
    sell_day = 0
    low = stock_price_list[0]
    low_position = 0
    for i in range(1, len(stock_price_list)):
        current_profit = stock_price_list[i] - low
        if current_profit > max_profit:
            max_profit = current_profit
            buy_day = low_position
            sell_day = i
        if stock_price_list[i] < low:
            low = stock_price_list[i]
            low_position = i
    print("Maximum Profit:", max_profit)
    print("Buying Day:", buy_day + 1)
    print("Selling Day:", sell_day + 1)
    print("Welcome to the stock price profit analyzer")
    print("1. add stock price: ")
    print("2. find maximum profit: ")
    print("3. find minimum loss: ")
    print("4. find best buy and sell days: ")
    print("5. exit: ")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_stock_price()
    elif choice == 2:
        find_maximum_profit()
    elif choice == 3:
        find_minimum_loss()
    elif choice == 4:
        find_best_buy_sell_days()
    elif choice == 5:
        print("Goodbye")
        break
    else:
        print("Invalid choice")

    
