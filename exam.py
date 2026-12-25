# total = 0
# user  = int(input("Input the number: "))
# for i in range ( 3,user,3):
#     total += i
# print("Total: ",total)
#
# total = 0
# user = int(input("Input the number: "))
# for i in range ( 1,user+1):
#     if i % 3  == 0 :
#         total += i
# print("Total: ",total)
#
#
# total = 0
# count_1  = 0
# while True:
#     user = int(input("Enter a number (0 to stop): "))
#     if user > 0:
#         count_1 += 1
#         total += user
#     elif user < 0:
#         count_1  += 0
#         total += 0
#     elif user == 0:
#         if count_1 == 0:
#             print("You have not entered  number")
#             break
#         else:
#             average = total / count_1
#             print("Total: ", total)
#             print("total positive is: ", count_1)
#             print("total average is: ", average)
#             break

#
# user  = int(input("Enter the number:"))
# for i  in range ( 1,11, 1):
#     print(f"{i} * {user} = {i * user}")
#
# count = 0
# user = int(input("Enter the number: "))
# for i in range ( 1, user+1,1):
#     if user % i == 0:
#         count += 1
#         print(i)
# print("Number of divisors:", count)

# digits = 0
# digit_sum = 0
# largest = 0
# user = int(input("Enter a non-negative integer: "))
# while user < 0:
#     user = int(input("Invalid. Enter a non-negative integer: "))
# if user == 0:
#     digits = 1
# else:
#     while user > 0:
#         digit = user % 10
#         digits += 1
#         digit_sum += digit
#         if digit > largest:
#             largest = digit
#         user = user // 10
# print("Digits:", digits)
# print("Digit sum:", digit_sum)
# print("Largest digit:", largest)
#
# x = 1
# for i in range(1, 5):
#     if i % 2 == 0:
#         x = x * 2
#     else:
#         x = x + 3
#     print(i, x)
#

# def classify_temperature(value):
#     if value <= 0:
#         return "Freezing"
#     elif 0 < value < 15:
#         return "cold"
#     elif 15 <= value < 25:
#         return "mild"
#     elif  value >= 25:
#         return "warm"
#
# user = int(input("Enter the value please: "))
# final_answer = classify_temperature(user)
# print(final_answer)
#


# def count_positive(values):
#     count = 0
#     for value in values:
#         if value > 0:
#             count += 1
#     return count
# numbers = [4, -2, 0, 7, -1, 5]
# print(count_positive(numbers))

# def minimum(values):
#     total_min = values[0]
#     for value in values:
#         if value < total_min:
#             total_min = value
#     return total_min
#
# def maximum(values):
#     total_max = values[0]
#     for value in values:
#         if value > total_max:
#             total_max = value
#     return total_max
# def average(values):
#     total_value = 0
#     for value in values:
#         total_value += value
#     return total_value / len(values)
# values = [18, 12, 25, 7, 20]
# print("Minimum",minimum(values))
# print("Maximum",maximum(values))
# print("Average",average(values))
#

# def count_vowels(text):
#     total = 0
#     vowels = ['a', 'e', 'i', 'o', 'u']
#     for i in text:
#         if i.lower() in vowels:
#             total +=  1
#     return total
# x  ="Education"
# print(count_vowels(x))
#


# def find_first(values, target):
#     for index, value in enumerate(values):
#         if value == target:
#             return index
#     return -1
#
# values = [8, 3, 7, 3, 9]
# print(find_first(values, 3))
# print(find_first(values, 5))

# def reversed_copy(values):
#     return values[::-1]
# print(reversed_copy([10, 20, 30, 40]))

#
# def is_palindrome(text):
#     if text.lower() == text[::-1]:
#         return True
#     else:
#         return False

# def values_in_range(values, low, high):
#     final = []
#     for  i   in values:
#         if low <= i <= high:
#             final.append(i)
#     return final
# numbers = [4, 17, -3, 10, 25, 8]
# print(values_in_range(numbers, 5, 20))


# def average(values):
#     total = 0
#     for i in values:
#         total += i
#     return total / len(values)
# def count_passed(values):
#     count  = 0
#     for j in values:
#         if j >= 18:
#             count += 1
#     return count
# def best_score(values):
#     high = scores[0]
#     for k in values:
#         if k > high:
#             high = k
#     return high
# def passed_scores(values):
#     pass_list= []
#     for i in values:
#         if i >= 18:
#             pass_list.append(i)
#     return pass_list
# scores = [23, 18, 27, 14, 30, 21, 17, 25]
# print(average(scores))
# print(count_passed(scores))
# print(best_score(scores))
# print(passed_scores(scores))
#
#
user = int(input("Enter how many number you want to add: "))
temperature_list = []
for i in range (user):
    temperature = float(input("Enter temperature: "))
    temperature_list.append(temperature)
def average(temperature_list):
    total = 0
    for i  in  (temperature_list):
        total += i
    average = total / len(temperature_list)
    return average
def count_above(temperature_list, threshold):
    count = 0
    for m in temperature_list:
        if m > threshold:
            count += 1
    return count
def extremes(temperature_list):
    high = temperature_list[0]
    low = temperature_list[0]
    for j in temperature_list:
        if j > high:
            high = j
        if j < low:
            low = j
    return  low,high
print(average(temperature_list))
print(count_above(temperature_list, average(temperature_list)))
print(extremes(temperature_list))




