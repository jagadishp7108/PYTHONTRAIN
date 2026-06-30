price=float(input("Enter Price: "))
NumberOfTickects=int(input("Enter the number of tickects:"))
category=int(input("Enter 1 or 0"))
amount=price*NumberOfTickects
discount=0
# Edge cases
if NumberOfTickects>15:
    discount+=20
if category==1:
    discount+=5

if discount>0:
    amount=amount-(amount*discount/100)
    # totalprice-discount
    if NumberOfTickects>15 and category==1:
        print("Discount Applied- 1.MaxTickect and 2.Student")
    elif NumberOfTickects>15:
        print("Maxmimum Discount applied")
    else:
        print("Student Discount only")
else:
    print("No Discount")
print("Total Amount:",amount)