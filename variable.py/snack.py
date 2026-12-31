def calculate_change(paid,price):
    change = paid - price
    return change
snack_price=25
print("Snack vending machine.")
print("Snack price is $",snack_price)
print("Accepted denominations are $1, $5, $10, $25")
total_inserted=0
coins_inserted=0
while True:
    coin=int(input("Insert a coin (1, 5, 10, or 25): "))
    if coin!= 1 and coin != 5 and coin != 10 and coin != 25:
        print("Invalid coin. Please insert a valid denomination.")
        continue
    total_inserted += coin
    coins_inserted += 1
    print("inserted:",coin,"Total inserted: $",total_inserted)
    if total_inserted >= snack_price:
        print("Enough money inserted. Dispensing snack...")
        break
change_due = calculate_change(total_inserted, snack_price)
if change_due == 0:
    pass
else:
    print("Please insert more money. You still owe $", change_due)
print("Snack price is $", snack_price)
print("Coins inserted:", coins_inserted)
print("Total inserted: $", total_inserted)
print("Change due: $", change_due)
