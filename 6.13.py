car_speed = int(input("Enter the speed of the vehicle (in km/h): "))
speed_limit_min = 40
speed_limit_max = 140
if car_speed <= speed_limit_min:
    print('Invalid car speed')
elif car_speed > speed_limit_max:
    print('Driving to fast')
else:
    print('your speed is in limits')