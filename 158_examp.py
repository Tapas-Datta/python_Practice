def minimum(values):
    low = values[0]
    for value in values:
        if value <low:
            low = value
    return low
def maximum(values):
    high = values[0]
    for i in values:
        if i  > high:
            high = i
    return high
def average(values):
    total = 0
    for i  in values:
        total += i
    return total / len(values)

values = [18, 12, 25, 7, 20]
print(minimum(values))
print(maximum(values))
print(average(values))

def count_vowels(text):
    count = 0
    text = text.lower()
    text = text.replace(" ","")
    for word in text:
        if word == 'a':
            count += 1
        elif word == 'e':
            count += 1
        elif word == 'i':
            count += 1
        elif word == 'o':
            count += 1
        elif word == 'u':
            count += 1
    return count
def count_digits(text):
    count_1 = 0
    for word in text:
        if word.isdigit():
            count_1 += 1
    return count_1

def count_character(text, target):
    count_3 =0
    for word in text:
        if word == target:
            count_3 += 1
    return count_3


user =  input("Enter the word please: ")
target_1 = input("Enter the target word: ")
final = count_vowels(user)
final_1 = count_digits(user)
final_3 = count_character(user,target_1)
print("count vowels is: ",final,final_1,final_3)
