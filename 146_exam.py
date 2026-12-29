def is_palindrome(text):
    text = text.lower()
    final = text[::-1]
    if final== text:
        return True
    else:
        return False
user = input("Enter the text")
print(user,is_palindrome(user))

def values_in_range(values, low, high):
    final = []
    for value in values:
        if value >= low and value <= high:
            final.append(value)
    return final
numbers = [4, 17, -3, 10, 25, 8]
print(values_in_range(numbers, 5, 20))

def average(values):
    total= 0
    for value in values:
        total += value
    return total/len(values)

def count_above(values, threshold):
    count = 0
    for i in values:
        if i > threshold:
            count += 1
    return count
def extremes(values):
    high  = values[0]
    low = values[0]
    for k in values:
        if k > high:
            high = k
        if k < low:
            low = k
    return high, low

user  = int(input("enter how many measerment you want to add: "))
list_1 = []
for i in range(user):
    m = float(input("enter your value serially: "))
    list_1.append(m)
    
avg = average(list_1)
mini, maxi = extremes(list_1)
above = count_above(list_1, avg)
print("Measurements:", list_1)
print("Average:", avg)
print("Minimum:", mini)
print("Maximum:", maxi)
print("Above average:", above)