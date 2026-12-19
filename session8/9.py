def max_retry(times):
    def decorator(func):
        y=0
        d=0
        def wrapper(*args,**kwargs):
           nonlocal y
           nonlocal d
           y+=1
           c=func(*args,**kwargs)
           if y<=times:
            d=c
            return c
           else:
            return d
        return wrapper
    return decorator
@max_retry(3)
def add(x,y):
    return x+y
print(add(1,2))
print(add(3,4))
print(add(5,6))
print(add(10,10))