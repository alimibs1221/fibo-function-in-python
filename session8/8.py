def max_saed(func):
    b=[]
    def wrapper(*args,**kwargs):
        c=func(*args,**kwargs)
        b.append(c)
        a=b[0]
        for i in b:
            if i>a:
                a=i
        return a
    return wrapper
@max_saed
def add(x,y):
    return x+y
add(3,4)
add(5,6)
print(add(1,2))
add(5,3)