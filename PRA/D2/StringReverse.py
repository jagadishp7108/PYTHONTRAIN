name=input("Enter the String:")
mid=len(name)//2
# name[start:end]
firstPart=name[:mid]
secondPart=name[mid:]
# reverse
firstPart=name[:mid]
revFirstPart=firstPart[::-1]
revSecondPart=secondPart[::-1]
result=revFirstPart+revSecondPart
print(result)