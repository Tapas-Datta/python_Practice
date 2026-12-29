# def classify_temperature(value):
#     if value <= 0:
#         return "freezing"
#     elif value <= 15:
#         return "cold"
#     elif value <= 25:
#         return "mild"
#     else:
#         return "warm"
# for i in range(3):
#     user = int(input("Enter the temperature serially: "))
#     result=classify_temperature(user)
#     print(f"{user}->{result}")
#
#
# def count_positive(value):
#     count_positive = 0
#     count_negative = 0
#     count_zero = 0
#     for values in value:
#         if values < 0:
#            count_negative += 1
#         elif values > 0:
#             count_positive += 1
#         else:
#             count_zero += 1
#     return count_positive, count_negative, count_zero
# number_list = []
# user = int(input("Enter how many number you want to add"))
# for i in range(user):
#     user_1 = int(input("Enter number"))
#     number_list.append(user_1)
# print(number_list)
# positive ,negative,zero = count_positive(number_list)
# print(positive)
# print(negative)
# print(zero)


# def minimum(values):
#     low = values[0]
#     for value in values:
#         if value < low:
#             low = value
#     return low
# def maximum(values):
#     high = values[0]
#     for value in values:
#         if value > high:
#             high = value
#     return high
# def average(values):
#     total = 0
#     for value in values:
#         total += value
#     average = total / len(values)
#     return average
# number_list= []
# for j in range (5):
#     user = int(input("enter the number serially: "))
#     number_list.append(user)
# mini,maxi,avg = minimum(number_list),maximum(number_list),average(number_list)
# print("minimum is",mini)
# print("maximum is",maxi)
# print("average is",avg)

# def count_vowels(text):
#     vowels = 0
#     for char in text:
#         if char.lower() in "aeiou":
#             vowels += 1
#     return vowels
# def count_digits(text):
#     digit = 0
#     for char in text:
#         if char.isdigit():
#             digit += 1
#     return digit
# user = input("Enter a string: ")
# total, total_1 = count_vowels(user) , count_digits(user)
# print(total)
# print(total_1)
#
#
# def find_first(values, target):
#     for i , j in enumerate(values):
#         if j == target:
#             return i
#     return -1
# values = [8, 3, 7, 3, 9]
# print(find_first(values, 9))

# def reversed_copy(values,user):
#     final = values[:]
#     for i in range(user):
#         final_1 = final[::-1]
#     return final_1
# user_1 = int(input("how many times you want to reverse: "))
# number = [10, 20, 30, 40]
# print(reversed_copy(number,user_1))




