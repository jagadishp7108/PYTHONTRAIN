numbers=list(map(int,input("Enter the list: ").split()))
k=int(input("Enter the thrushold value k:"))
freq=dict()

for num in numbers:
    freq[num]=freq.get(num,0)+1

for key,value in freq.items():
    if value>k:
        print(f"{num}:{value} times")