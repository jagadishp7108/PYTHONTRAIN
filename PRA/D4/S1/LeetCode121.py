prices=eval(input('Enter the prices:'))
minpr= float('inf')
maxp=0

for i in prices:
    minpr=min(minpr,i)
    maxp=max(maxp,i-minpr)
print(maxp)
'''
#KADEN'S ALGO

current_sum=0
maxp=0
for i in range (1,len(prices)):
   diff=prices[i]-prices[i-1]
   
   current_sum=max(0,current_sum + diff)
   maxp=max(maxp,current_sum)
print(maxp)'''