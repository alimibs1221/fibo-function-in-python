from functools import wraps
def log_action(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        try:
            a=func(*args,**kwargs)
            return a
        except:
            return f"func name:{func.__name__} status:eror"
    return wrapper
@log_action
def save():
    save1=dict()
    a=save1["key"]=save.__name__
    return a
a=save(2)
print(a)