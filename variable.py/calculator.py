#FARMER HARVEST CALCULATOR
# Assignment operator
field1=20
field2=30
field3=50
field4=60
field5=70
#arithmetic operator
total_harvest=field1+field2+field3+field4+field5
average_harvest=total_harvest/5
print("Total Harvest:", total_harvest)
print("Average Harvest:", average_harvest)
price_per_kg=15
earnings=total_harvest*price_per_kg
print("Total Earnings:", earnings)
bags=total_harvest//25
leftover=total_harvest%25
print("Fully packed bags:", bags)
print("Leftover produce:", leftover)
last_year=int(input("Enter last year's total harvest: "))
print("Better than last year:", total_harvest>last_year)
print("Worse than last year:", total_harvest<last_year)
print("Same as last year:", total_harvest==last_year)
print("At least as good as last year:", total_harvest>=last_year)
total_harvest+=10
print("Total Harvest after adding bonus:", total_harvest)
total_harvest-=5
print("Total Harvest after saving the seeds:", total_harvest)
bags=total_harvest//25
leftover=total_harvest%25
print("Fully packed bags after adjustments:", bags)