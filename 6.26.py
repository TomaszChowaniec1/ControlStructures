code = 1234
attempt = 0

while attempt < 3:
    pin = int(input("Enter your PIN: "))
    if pin == code:
        print("PIN accepted. You may proceed.")
        break
    else:
        attempt += 1
        print("Incorrect PIN. Try again.")

if attempt == 3:
    print("Your card has been blocked.")
