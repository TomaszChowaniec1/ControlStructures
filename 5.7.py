import time
number = int(input("Enter the number of seconds: "))

# Dictionary for the last 5 seconds
words = {
    5: "five",
    4: "four",
    3: "three",
    2: "two",
    1: "one"
}

while number > 0:
    if number in words:
        print(words[number])
    else:
        print(number)

    time.sleep(1)
    number -= 1

print("Time's up!")