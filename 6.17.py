hour_format = input("Enter your hour in hh:mm system:")

hours = int(hour_format[0:2]) % 12
minutes = hour_format[3:5]
new_format = f"{hours}:{minutes}"
if hour_format[0:2] >= "12":
    new_format += " PM"
else:
    new_format += " AM"

print(f"The hour in 12-hour system is: {new_format}")