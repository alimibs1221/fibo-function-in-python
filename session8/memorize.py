def memorize(times):
    def decorator(func):
        x=[]
        def wrapper(*args,**kwargs):
            a=func(*args,**kwargs)
            x.append(a)
            print(x)
            if times<len(x):
                for i in x:
                    x.pop(0)
            return x
        return wrapper
    return decorator
    
@memorize(2)
def sq(x):
    return x*x
print(sq(1))
print(sq(2))
print(sq(3))
print(sq(4))