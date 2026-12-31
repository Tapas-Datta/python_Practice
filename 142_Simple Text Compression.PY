user = input("Enter non empty string to compress: :")
count = 0
compressed = ""
for i in range(1,len(user)):
    if user[i] == user[i-1]:
        count += 1
    else:
        compressed += user[i-1] + str(count)
        count = 1
compressed += user[-1] + str(count)
print("Original string:", user)
print("Compressed string:", compressed)
print("original length:", len(user))
print("Compressed length:", len(compressed))
