from functools import wraps
def log(func):
    @wraps(func)
    def wrapper():
        print("salam")
        func()
        print("khodafez")
    return wrapper
@log
def add():
    print(2+3)
add()
print(add.__name__)