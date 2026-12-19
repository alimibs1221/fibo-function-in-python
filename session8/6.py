def retry(times):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for i in range(times):
                result=func(*args,**kwargs)
            return result
        return wrapper
    return decorator
@retry(3)
def hi():
    print("salam")
hi()