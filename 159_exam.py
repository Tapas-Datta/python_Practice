def find_first(values, target):
    for i,j  in enumerate(values):
        if j == target:
            return i
    return -1


value_1 = [8, 3, 7, 3, 9]
print(find_first(value_1, 3))
print(find_first(value_1, 5))



def is_palindrome(text):
    text = text.lower()
    new = text[::-1]
    if new == text:
        return True
    else:
        return False
user = input("Enter the word")
final = is_palindrome(user)
if final ==  True:
    print("The words is palindrome")
else:
    print("The words is not palindrome")

def reversed_copy(values):
    new = values[::-1]
    return new
print(reversed_copy([10, 20, 30, 40]))

def reversed_copy(values):
    new = values[::-1]
    return new
print(reversed_copy([10, 20, 30, 40]))

def reversed_copy(values):
    new_list = []
    for i in range (len(values) -1 ,-1, -1):
        new_list.append(values[i])
    return new_list
print(reversed_copy([10, 20, 30, 40]))

def values_in_range(values, low, high):
    new_list = []
    for i in values:
        if low<= i <= high:
            new_list.append(i)
    return new_list
numbers = [4, 17, -3, 10, 25, 8]
print(values_in_range(numbers, 5, 20))



