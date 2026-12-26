pass_list = list(map(int,input("Enter the score: ").split()))
high = pass_list[0]
low = pass_list[0]
total = 0
pass_count = 0
fail_count = 0
for i in pass_list:
    total += i
    if i >= 18:
        pass_count += 1
    if i < 18 :
        fail_count += 1
    if i > high:
        high = i
    if i < low:
        low = i
average = total / len(pass_list)

print("Number list: ",pass_list)
print(f"Average score is: {average:.2f}")
print("Pass count is: ",pass_count)
print("Fail count is: ",fail_count)
print("High score is: ",high)
print("Low score is: ",low)


