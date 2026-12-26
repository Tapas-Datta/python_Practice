def is_normalized_palindrome(text):
    text = text.lower()
    text = text.replace(" ","")
    if text == text[::-1]:
        return True
    else:
        return False
user = input("Enter your word: ")
if is_normalized_palindrome(user) == True:
    print("Palindrome")
else:
    print("Not Palindrome")