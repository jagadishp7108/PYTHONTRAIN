def climbstairs(n):
    if n==1 or n==0:
        return 1
    return climbstairs(n-1) + climbstairs(n-2)
# CALL the function
print(climbstairs(5))