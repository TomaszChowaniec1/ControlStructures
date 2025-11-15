Dog_age = int(input("Enter your dog's age in human years: "))
if Dog_age <= 2:
    dog_years = Dog_age * 10.5
else:
    dog_years = 21 + (Dog_age - 2) * 4

print(f"Your dog's age in dog years is: {dog_years}")