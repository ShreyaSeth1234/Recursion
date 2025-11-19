def digit(n):
    if n==0:
        return 0
    else:
        return n % 10 + digit(n//10)
    
n=int(input())

print(digit(n))

    
    