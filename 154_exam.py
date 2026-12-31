user = input("Enter the non empty string: ")
count = 1
compressed = ""
for i in range( 1, len(user)):
    if user[i] == user [i-1]:
        count +=1
    else:
        compressed += user[i-1] + str(count)
        count = 1
compressed += user[-1] + str(count)
print("Compressed string:", compressed)
print("Original string:", user)
print("Compressed string length:", len(compressed))
print("original string length:", len(user))
