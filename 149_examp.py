def is_normalized_palindrome(text):
    text = text.lower()
    text = text.replace(" ","")
    if text == text[::-1]:
        return True
    else:
        return False
user = input("Enter your text: ")
final = is_normalized_palindrome(user)
if final == True:
    print("that is palindrome")
else:
    print("that is not palindrome")