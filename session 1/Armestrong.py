n=int(input("->"))
a=n
b=len(str(n))
sum=0
while n>0:
    d=n%10
    sum=sum + d**b
    n=n//10
if sum==a:
    print("Armestrong")
else:
    print("Not Armestrong")