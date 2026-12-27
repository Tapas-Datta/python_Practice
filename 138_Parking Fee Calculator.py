fess_list = []
while True:
    user = float(input("Enter your hours: "))
    if user < 0:
        print("Invalid hours!")
        continue
    if user != int(user):
        user = int(user) + 1
    if user != 0 :
        if user <=1:
            hours = 2
            print("Duration is", user)
            print("fees: ", hours)
            fess_list.append(hours)
        elif user <= 5:
            hours = ( 1 * 2) + (( user - 1) * 1.5)
            print("Duration is", user)
            print("fees: ", hours)
            fess_list.append(hours)
        elif 5 < user:
            hours  = ( 1 * 2) + ( 4 * 1.5) +(( user - 5) * 1 )
            if hours > 12:
                hours = 12
            print("Duration is", user)
            print("fees: ", hours)
            fess_list.append(hours)
    else:
        print("Total Vehicles processed: ", len(fess_list))
        print("Total money: ", sum(fess_list))
        if fess_list:
            print("Highest: ", max(fess_list))
        else:
            print("Highest: 0")
        break