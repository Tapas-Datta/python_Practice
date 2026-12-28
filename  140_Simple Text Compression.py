

user = input("Please enter your non empty string: ")
count = 1
compressed = ""
for i in range( 1,len(user)):
    if user[i] == user[i-1]:
        count += 1
    else:
        compressed += user[i -1 ] +str(count)
compressed += user[-1] + str(count)
print("Original string:", user)
print("Compressed string:", compressed)
print("Original length:", len(user))
print("Compressed length:", len(compressed))
if len(compressed) < len(user):
    print("Compression successful: Yes")
else:
    print("Compression successful: No" )




