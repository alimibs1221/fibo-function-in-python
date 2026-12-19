def calculate(a,b,c):
    if b=="+":
        return a+c
    elif b=="-":
        return a-c
    elif b=="*":
        return a*b
    elif b=="/":
        return a/b
    else:
        return "eror"
k=int(input("enter a number ->"))
l=input("enter  a math sign ->")
p=int(input("enter a number ->"))
print(calculate(k,l,p))