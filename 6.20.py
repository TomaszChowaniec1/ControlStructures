Dec_number = int(input("Enter a decimal number: "))

if Dec_number == 0:
    print("The binary number is: 0")
else:
    original = Dec_number
    bin_number = ""

    while Dec_number > 0:
        remainder = Dec_number % 2
        bin_number = str(remainder) + bin_number
        Dec_number = Dec_number // 2

    print(f'{original}(10) = {bin_number}(2)')
