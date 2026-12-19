def log(func):
    def wrapper(*args,**kwargs):
        print("start")
        x=func(*args,**kwargs)
        print("end")
        return x
    return wrapper
@log
def add(a,b):
    return a+b
print(add(3,4))
