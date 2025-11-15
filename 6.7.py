age = int(input('Enter your age: '))
if age < 13:
    print("child")
elif age < 19:
    print("Teen")
elif age < 20 and age < 65:
    print("Adult")
elif age >= 65:
    print("Senior")