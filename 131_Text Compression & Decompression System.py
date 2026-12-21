text_list = []
def add_text():
    global text_list
    user = input("Enter your text: ")
    if user == "":
        print("Please enter some text.")
        return
    else:
        text_list.extend(user)
compress_list = []
def compress_text():
    compress_list.clear()
    if not text_list:
        print("Empty list!")
        return
    count = 1
    for i in range(1, len(text_list)):
        if text_list[i] == text_list[i-1]:
            count += 1
        else:
            compress_list.append((text_list[i-1], count))
            count = 1
    compress_list.append((text_list[-1], count))
decompress_list = []
def decompress_text():
    decompress_list.clear()
    if not compress_list:
        print("Please compress the text first!")
        return
    for ch, count in compress_list:
        decompress_list.extend([ch] * count)
def compare_length():
    if not compress_list:
        print("Please compress the text first!")
        return
    compressed_length = 0
    for ch, count in compress_list:
        compressed_length += len(str(count)) + 1 + len(ch)
    print("Original text length:", len(text_list))
    print("Compressed text length:", compressed_length)
def display_results():
    if not compress_list or not decompress_list:
        print("Please compress and decompress the text first!")
        return
    print("Original text:", "".join(text_list))
    print("Compressed text:", "".join(str(count) + "#" + ch for ch, count in compress_list))
    print("Decompressed text:", "".join(decompress_list))
while True:
    print("""
1. Add Text
2. Compress Text
3. Decompress Text
4. Compare Length
5. Display Results
6. Exit
""")
    user_choice = int(input("Enter your choice: "))
    if user_choice == 1:
        add_text()
    elif user_choice == 2:
        compress_text()
    elif user_choice == 3:
        decompress_text()
    elif user_choice == 4:
        compare_length()
    elif user_choice == 5:
        display_results()
    elif user_choice == 6:
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")