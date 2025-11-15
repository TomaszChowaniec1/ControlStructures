num_products = int(input("Enter the number of products purchased: "))
Price = int(input("Enter the price of a single product: "))
if num_products <= 2:
    print('There is no discount')
else:
    discount = Price * 0.25
    new_price = Price - discount
    print(f'The price after discount is: {new_price}')
    print(f'you have to pay: {new_price * num_products}')