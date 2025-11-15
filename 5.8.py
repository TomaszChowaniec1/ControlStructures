balance = 1500
pin = "1234"
choice = input("Enter 'w' to withdraw or 'd' to deposit: or 'c' to check balance ").lower()
enter_pin = input("Enter your PIN: ")
if enter_pin != pin:
    print("Invalid PIN.")
    exit()
if choice == 'w':
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Insufficient funds.")
    else:
        balance -= amount
        print(f"Withdrew {amount}. New balance is {balance}.")
elif choice == 'd':
    amount = float(input("Enter amount to deposit: "))
    balance += amount
    print(f"Deposited {amount}. New balance is {balance}.")
elif choice == 'c':
    print(f"Your current balance is {balance}.")
else:
    print("Invalid choice.")

change_pin = input("Do you want to change your PIN? (y/n): ").lower()
if change_pin == 'y':
    new_pin = input("Enter new PIN: ")
    new_pin = len(new_pin) == 4 and new_pin.isdigit(4)
    print("PIN changed successfully.")
else:
    print("PIN not changed. It must be 4 digits long.")

