def MC(n):
    if n>100:
        return n-10
    return MC(MC(n+11))
# Driver Code
n=int(input('Enter the number:'))
print('Number:',MC(n))