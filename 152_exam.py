fees_list = []
while True:
    hour = float(input("Enter how many hours do  you want to put"))
    user = int(hour)
    if user <  hour:
        hours = user + 1
    else:
        hours = user
    if hours != 0 :
        if hours <= 1:
            fee = hours * 2
            fees_list.append(fee)
            print("Fees is: ",fee)
        elif hours <=5:
            fee = 2 + (( hours - 1 ) * 1.5)
            fees_list.append(fee)
            print("Fees is: ", fee)
        elif hours > 5:
            fee = 2 + 7.5 + ( hours - 5 ) * 1
            if fee > 12:
                fee = 12
            else:
                fee = fee
            fees_list.append(fee)
            print("Fees is: ", fee)
    if hours == 0:
        if not fees_list:
            print("Not vehicle passed")
        else:
            total = 0
            high = fees_list[0]
            for i in fees_list:
                total += i
                if i > high:
                    high = i
            print("Total Vehicles processed: ", len(fees_list))
            print("Total collected: ", total)
            print("Highest fee:", high)
 
