def thirdMax(nums):
    unique = set(nums)
    unique = sorted(unique, reverse=True)
    
    if len(unique) >= 3:
        return unique[2]
    return unique[0]
    
# Main
nums = list(map(int, input("Enter the numbers separated by space: ").split()))
print(thirdMax(nums))