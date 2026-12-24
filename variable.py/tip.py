def total(bill_amount,tip):
    total=bill_amount*(1+0.01*tip)
    total=round(total,2)
    print("Total bill amount with tip is: $",total)
total(150,50)