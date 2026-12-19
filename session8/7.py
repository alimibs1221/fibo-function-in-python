def answer(func):
    x=[]
    y=0
    def wrapper(*args,**kwargs):
        nonlocal y
        y+=1
        x.append(func(*args,**kwargs))
        print(y)
        return x
    return wrapper
@answer
def add(x,y):
    return x+y
add(3,4)
print(add(5,6))
print(add(7,8))
