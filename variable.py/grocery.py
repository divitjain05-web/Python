print("=== Grocery Billing Queue ===\n")

low_price_items = 0
medium_price_items = 0
high_price_items = 0
customers_served = 0
total_sales = 0
billing = True

while billing:
    customer_name = input("Enter customer name: ")
    item_count = int(input("How many items are they buying? "))

    if item_count <= 0:
        print("Item count must be greater than 0.")
        continue

    customer_total = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Enter item name: ")
        price = int(input("Enter item price: "))
        quantity = int(input("Enter item quantity: "))

        if price <= 0 or quantity <= 0:
            print("Price and quantity must be greater than 0.")
            continue

        item_total = price * quantity
        print(f"{item_name}: {quantity} x {price} = {item_total}")
        customer_total += item_total

        if price < 50:
            low_price_items += quantity
        elif price <= 100:
            medium_price_items += quantity
        else:
            high_price_items += quantity

        item_number += 1

    customers_served += 1
    total_sales += customer_total
    print(f"Total for {customer_name}: {customer_total}")

    next_customer = input("Next customer? (yes/no): ").lower()
    if next_customer != "yes":
        billing = False

bands = [
    ("Low price items", low_price_items),
    ("Medium price items", medium_price_items),
    ("High price items", high_price_items),
]

for label, count in bands:
    print(f"{label}: ", end="")
    for _ in range(count):
        print("*", end="")
    print()

print("Customers served:", customers_served)
print("Total sales:", total_sales)