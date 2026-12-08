print("ATM Dispenser Machine.")
total_100=total_50=total_20=total_10=total_5=total_1=0
customers_served=0
total_dispensed=0
serving=True
while serving:
    name=input("Enter your name: ")
    amount=int(input("Hello " + name + ", enter the amount to withdraw: "))
    if amount<=0:
        print("Invalid amount. Please enter a positive value.")
        continue
    print("Dispensing cash...")
    remaining_amount=amount
    idx=1
    while idx<=6:
        if idx==1:
            value=100
        elif idx==2:
            value=50
        elif idx==3:
            value=20
        elif idx==4:
            value=10
        elif idx==5:
            value=5
        else:
            value=1
        count=remaining_amount // value
        if count>0:
            print(f"Dispensed {count} x ${value} bills.")
            remaining_amount-=count*value
            if value==100:
                total_100+=count
            elif value==50:
                total_50+=count
            elif value==20:
                total_20+=count
            elif value==10:
                total_10+=count
            elif value==5:
                total_5+=count
            else:
                total_1+=count
        idx+=1
    customers_served+=1
    total_dispensed+=amount
    print("Transaction complete. Thank you for using our ATM service!\n")
    again=input("Would you like to serve another customer? (yes/no): ").strip().lower()
    if again!="yes":
        serving=False
print("\n===== ATM SERVICE SUMMARY =====")
for slot in range(1, 7):
    if slot==1:
        value,total=100,total_100
    elif slot==2:
        value,total=50,total_50
    elif slot==3:
        value,total=20,total_20
    elif slot==4:
        value,total=10,total_10
    elif slot==5:
        value,total=5,total_5
    else:
        value,total=1,total_1
    if total>0:
        print(f"Total ${value} bills dispensed: {total}")
        for note in range (total):
            print("=",end="")
        print()
print(f"Total customers served: {customers_served}")
print(f"Total amount dispensed: ${total_dispensed}")