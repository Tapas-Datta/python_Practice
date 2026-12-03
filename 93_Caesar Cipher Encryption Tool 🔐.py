while True:

    print("\n1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1 or choice == 2:

        message = input("Enter your message: ")
        shift = int(input("Enter shift number: "))

        upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        lower = "abcdefghijklmnopqrstuvwxyz"

        result = ""
        if choice == 2:
            shift = -shift
        for word in message:
            if word in upper:
                index = upper.index(word)
                new_index = index + shift % 26
                result += upper[new_index]
            elif word in lower:
                index = lower.index(word)
                new_index = (index + shift) % 26
                result += lower[new_index]
            else:
                result += word
        print("Result:", result)
    elif choice == 3:
        print("Program Exited!")
        break

    else:
        print("Invalid Choice!")
        