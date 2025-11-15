Current_price = int(input("Enter current price of the product: "))
Previous_price = int(input("Enter previous price of the product: "))

sale = Previous_price - Current_price

reduced= sale / Previous_price * 100

if Current_price < Previous_price:
    print("Buy the product!!")
    print(f'Product price reduced by {reduced} ')