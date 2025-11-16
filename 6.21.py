Amount_coins= int(input("Enter the amount in PLN: "))

if Amount_coins // 5 > 0:
    coins_5 = Amount_coins // 5
    Amount_coins = Amount_coins % 5
else:
    coins_5 = 0

if Amount_coins // 2 > 0:
    coins_2 = Amount_coins // 2
    Amount_coins = Amount_coins % 2
else:
    coins_2 = 0

if Amount_coins // 1 > 0:
    coins_1 = Amount_coins // 1
    Amount_coins = Amount_coins % 1
else:
    coins_1 = 0

print(f'5 PLN coins: {coins_5}, 2 PLN coins: {coins_2}, 1 PLN coins: {coins_1}')