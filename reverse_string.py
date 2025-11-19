def reverse(n):
    if len(n)==1:
        return n
    else:
        return  n [::-1]
    
    #  return reverse(n[1:])+n[0]
    

n=input()
print(reverse(n))