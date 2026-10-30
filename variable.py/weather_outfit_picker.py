temperature=int(input("Enter the temperature in Celsius: "))
if temperature<20:
    outfit="jacket"
    print("It is cold today.")
    print("You should wear a", outfit)
else:
    outfit="t-shirt"
    print("It is warm today.")
    print("You should wear a", outfit)
is_raining=input("Is it raining? (yes/no): ")
if is_raining=="yes":
    print("You should also carry an umbrella.")
else:
    print("No need for an umbrella today.")
wind_speed=int(input("Enter the wind speed in km/h: "))
if wind_speed>30:
    print("It is windy today. You should wear a windbreaker.")
else:
    print("It is not too windy today. You do not need to bring a windbreaker.")
has_puddles=input("Are there puddles on the ground? (yes/no): ")
if has_puddles=="yes":
    shoes="boots"
    print("There are puddles on the ground. You should wear", shoes)
else:
    shoes="sneakers"
    print("The ground is dry. You can wear", shoes)
print(" ")
print("Weather check complete!")
print("Temperature:", temperature, "°C")
print("Raining:", is_raining)
print("Wind Speed:", wind_speed, "km/h")
print("Puddles on the ground:", has_puddles)
print("Recommended outfit: ", outfit, "and", shoes)
print("Thank you for using the Weather Outfit Picker with us!")