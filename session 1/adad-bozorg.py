a= int(input("->"))
r=0
while a>0:
    d=a%10
    if d>r:
        r=d
    a=a//10
print(r)
            