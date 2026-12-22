def greet_customer():#function creation
    print("Welcome to the lemonade stand!")
    print("Fresh lemonade just for you!")
greet_customer()#function call
price_per_cup=int(input("Enter the price per cup of lemonade: "))
cups_sold=int(input("Enter the number of cups sold: "))
def total_price(x, y):#function creation
    total=x * y
    return total
total=total_price(price_per_cup, cups_sold)#function call
print("The total sales is $",total)