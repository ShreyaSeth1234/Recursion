# def bit(n,i):
#     count=0
#     m=1>>i

#     n=n&m
#     if(n>0):
#         count+=1
#     return count


# n=int(input())
# print(bit)

n=int(input())
c=0
while(n>0):
    if(n&1==1):
        c+=1
    n>>1
print(c)
    
 

    