nums=list(map(int ,input("Enter values: ").split()))
even=0
odd=0

for num in nums:
    if num%2==0:
        even+=1
    else:
        odd+=1

print("Odd: ",odd)
print("Even: ",even)