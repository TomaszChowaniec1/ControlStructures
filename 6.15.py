Ean_num = (input("Enter the EAN number: "))
if len(Ean_num) != 13:
    print("Invalid EAN number")
else:
    print("Article number is correct")

if Ean_num[0:3] == "590":
    print("The product is from Poland")


