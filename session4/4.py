def fibo(x,a={}):
    if x<2:
        return 1
    if x in a.keys():
        return a.get(x)
    else:
        a[x]=fibo(x-1)+fibo(x-2)
        return a[x]
print(fibo(int(input("Enter a number :"))))
