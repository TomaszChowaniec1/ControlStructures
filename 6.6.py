hours = int(input("Enter hours you were on parking: "))
if hours <= 2:
    fee = 5
elif hours <= 6:
    fee = 15
elif hours >= 6:
    fee = 20

print(f"Parking fee is: {fee} dollars")