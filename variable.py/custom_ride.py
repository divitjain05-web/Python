print("Welcome to the Custom Rider!")
print("Step 1: Pick your vehicle")
print("1. Bike")
print("2. Car")
print( )
choice = input("Enter the number of your choice: ")
if choice == "1":
    print("step 2: You have chosen Bike. Please select your bike type:")
    print("1. Scooty")
    print("2. Mountain Bike")
    bike_choice = input("Enter the number of your choice: ")
    if bike_choice == "1":
        print("You have selected Scooty.")
        print("Speed: 60 km/h")
        print("Best for roads.")
    else:
        print("You have selected Mountain Bike.")
        print("Speed: 40 km/h")
        print("Best for mountains.")
elif choice == "2":
    print("step 2: You have chosen Car. Please select your car type:")
    print("1. Sedan")
    print("2. SUV")
    car_choice = input("Enter the number of your choice: ")
    if car_choice == "1":
        print("You have selected Sedan.")
        print("Speed: 120 km/h")
        print("Best for city roads.")
    else:
        print("You have selected SUV.")
        print("Speed: 100 km/h")
        print("Best for off-road.")
print("Your custom ride is ready! Enjoy your journey!")