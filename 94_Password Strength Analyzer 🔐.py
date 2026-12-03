
password = input("Enter Password: ")

upper = False
lower = False
number = False
special = False

for letter in password:
    if letter.isupper():
        upper = True
    elif letter.islower():
        lower = True
    elif letter.isdigit():
        number = True
    elif not letter.isalnum() and not letter.isspace():
        special = True

length = len(password)

count = 0

if length >= 8:
    count += 1
if upper:
    count += 1
if lower:
    count += 1
if number:
    count += 1
if special:
    count += 1

print("\nPassword Length:", length)
print("Uppercase:", "Yes" if upper else "No")
print("Lowercase:", "Yes" if lower else "No")
print("Number:", "Yes" if number else "No")
print("Special Character:", "Yes" if special else "No")

if count <= 2:
    print("Password Strength: Weak")
elif count == 3:
    print("Password Strength: Medium")
elif count == 4:
    print("Password Strength: Strong")
else:
    print("Password Strength: Very Strong")