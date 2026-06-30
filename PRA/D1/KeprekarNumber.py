n=int(input("Enter a number: "))
square=n*n #2025
digits=len(str(n))
right=square%(10**digits) #25
left=square//(10**digits)#20

if left+right==n:
    print("Keprekar Number")
else:
    print("Not Keprekar Number")

