'''nums=eval(input('Enter the list'))
target=input('Enter the target:')
dict={}

for i in enumerate(nums):
    complement=target-nums
     
    if complement in dict:
        print(dict[complement],' ',i)
        dict[nums]=i'''
        

a=eval(input('Enter the list:'))
d={}
target=int(input('Enter the target:'))
for i in range (len(a)):
    d[i]=a[i]
for i in range (len(d)):
    for j in range (i,len(d)):
        if (d[i]+d[j]==target and i!=j):
            print([i,j])