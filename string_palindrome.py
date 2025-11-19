n=input()
ans=1
a=len(n)
for i in range(a):
    sub=''
    for j in range(i,a):
        sub+=n[j]
        if sub==sub[::-1]:
            length=len(sub)
            if length>ans:
                ans=length

print(ans)
    

