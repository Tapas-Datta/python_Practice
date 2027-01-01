user = int(input("Enter the number: "))
if user != 0:
    if user > 0:
        print("This number is positive")
    elif user < 0:
        print("This number is negative")

    if user % 2 == 0:
        print("This number is even")
    else:
        print("This number is odd")
else:
    print("This number is zero")



total = 0
user = int(input("enter the number: "))
for j in range(3,user , 3):
    total += j
print(total)



total = 0
count = 0
user  = int(input("Please enter your number: "))
for j in range(1,user+1):
    if i % 3 == 0:
        total += j
        count += 1
print(total)
print(count)


while True:
    user = int(input("Enter a number: "))
    if user < 0 :
        print("invalid input.try again")
    elif user > 100:
        print("invalid input.try again")
    else:
        if user < 50:
            print("Insufficient")
        elif  user < 70:
            print("Satisfactory")
        elif user < 90:
            print("Good")
        elif user <= 100:
            print("Excellent")
        break

total = 0
count = 0
while True:
    user = int(input("enter value 0 to stop: "))
    if user != 0 :
        if user > 0:
            total += user
            count += 1
    if user == 0 :
        print("Positive values: ",count)
        print("Sum is: ",total)
        if count > 0:
            print("Average:", total / count)
        else:
            print("No positive values were entered.")
        break


user = int(input("Enter a number: "))
for i in range ( 1, 11):
    print(f"{i} * {user} = ", i* user)

count = 0
user = int(input("Enter the number:"))
for i in range ( 1, user+ 1) :
    if user % i == 0:
        count += 1
print("Number of divisors: ",count)
if count == 2:
    print("This number is prime")
else:
    print("This number is not prime")




count = 0
total = 0
highest = 0
user = int(input("Enter the number: "))
while user > 0:
    reminder = user % 10
    user = user // 10
    if reminder > highest:
        highest = reminder
    count +=1
    total += reminder
print("Largest number: ", highest)
print("Sum",total)
print("total digit: ",count)


user =int(input("Enter how many sales"))
while user <= 0:
    user = int(input("Invalid. Enter a positive number: "))
total_sales =0
maximum_sales =0
minimum_sales = 0
count = 0
count_1  = 0
for i in range( user):
    sales = int(input("Enter you sale: "))
    while sales < 0:
        print("Invalid sale amount. Try again.")
        sales = int(input("Enter your sale: "))
    total_sales += sales
    count += 1
    if sales > maximum_sales:
        maximum_sales = sales
    if sales < minimum_sales:
        minimum_sales = sales
    if sales >= 100:
        count_1 += 1
average_sales = total_sales /count
print("Total sales: ",total_sales)
print("Maximum sales: ",maximum_sales)
print("Minimum sales: ",minimum_sales)
print("Average sales: ",average_sales)
print("Number of sales 100 or equal to 5: ",count_1)
if total_sales < 500:
    print("Low sales day")
elif total_sales < 1500:
    print("Regular sales day")
else:
    print(" High sales day")









