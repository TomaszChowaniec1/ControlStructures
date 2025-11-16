x = int(input("enter coordinates of X:"))
y = int(input("enter coordinates of Y:"))

if x == 0 and y == 0:
    print("The point is at the origin (0,0).")
elif x > 0 and y > 0:
    print(f"Point P {x,y} is in first quadrant of the coordinate system.")

elif x < 0 and y > 0:
    print(f"Point P {x,y} is in seceond quadrant of the coordinate system.")

elif x < 0 and y < 0:
    print(f"Point P {x,y} is in third quadrant...")

elif x > 0 and y < 0:
    print(f"Point P {x,y} is in fourth quadrant....")
else:
    print("The point is not on the Axis.")