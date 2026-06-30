#Application of Lambda Parameters
# Input 'x' should be given by user as an individual but the output should be a list of those value using operation --> Operation= a*a
#i=[1,2,3,4]
a=list(map(lambda x:int(x)*int(x),input('Enter the digits: ').split()))
print(a)