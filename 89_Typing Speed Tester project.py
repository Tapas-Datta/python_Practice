import time
word =" Python is a powerful programming language"

start_time = time.perf_counter()
user  = input("Enter the word")

end_time = time.perf_counter()
time_taken = end_time - start_time
wpm = len(user.split()) / (time_taken / 60)
print("Time taken: ",round(time_taken) , "seconds")
print("Time taken: ",round(wpm) , "minutes")
