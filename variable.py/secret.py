name=input("What is your name?")
gadget=input("What is your favorite gadget?")
agent_number=7
speed_rating=9.5
mission_count=12
height_m=1.65
is_active=True
print("name data type is", type(name))
print("gadget data type is", type(gadget))
print("agent_number data type is", type(agent_number))
print("speed_rating data type is", type(speed_rating))
print("mission_count data type is", type(mission_count))
print("height_m data type is", type(height_m))
print("is_active data type is", type(is_active))
agent_number_text=str(agent_number)
speed_rating_text=int(speed_rating)
mission_count_text=str(mission_count)
print(type(agent_number_text))
print(type(speed_rating_text))
print(type(mission_count_text))
first_three_letters=name[0:3]
last_letter=name[-1]
print("First three letters of the name:", first_three_letters)
print("Last letter of the name:", last_letter)
join=first_three_letters + last_letter
print("Joined letters:", join)