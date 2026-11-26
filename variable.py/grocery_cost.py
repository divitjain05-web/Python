print("=== GROCERY COST COMPARISON TOOL ===")
rice_price = 12
milk_price = 4
fruit_price = 8
number_of_baskets = 2
family_members = 4
cost_per_person = (rice_price + milk_price + fruit_price) * number_of_baskets / family_members
print("Cost per person this week:", cost_per_person)
total_items = int(input("Enter the total number of items purchased: "))
people = int(input("Enter the number of people sharing the cost: "))
if total_items % people == 0:
    print("The items divide equally among the people.")
else:
    remainder = total_items % people
    print(f"The items do not divide equally. {remainder} item(s) left over.")
weekly_average = 72.5
store_a_average = 70
store_b_average = 75
store_c_average = 80
if weekly_average < store_a_average and weekly_average < store_b_average and weekly_average < store_c_average:
    verdict = "cheaper than all three stores"
elif weekly_average > store_a_average and weekly_average > store_b_average and weekly_average > store_c_average:
    verdict = "more expensive than all three stores"
else:
    verdict = "somewhere in between the three stores"
print("\n=== SUMMARY ===")
print("Cost per person this week :", cost_per_person)
print("Weekly average :", weekly_average)
print("Verdict :", verdict)