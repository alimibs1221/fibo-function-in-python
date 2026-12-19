def compose(*decorators):
    def decorator(func):
            r=func
            for i in decorators:
                r=i(r)
            return r
    return decorator
def double(func):
    def wrapper(*args,**kwargs):
        print("ssasa")
        return func(*args,**kwargs)
    wrapper.__name__=func.__name__
    return wrapper
def add_one(func):
    def wrapper(*args,**kwargs):
        print("jhjgj")
        return func(*args,**kwargs)
    wrapper.__name__=func.__name__
    return wrapper

@compose(double,add_one)
def f(x):
    return x
print(f(5))