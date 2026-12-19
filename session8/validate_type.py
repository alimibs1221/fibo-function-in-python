def validate_type(**kwargs):
    def decorator(func):
        e=len(kwargs)
        l=kwargs
        def wrapper(*args,**kwargs):
            x=[]
            r=len(kwargs)
            r1=len(args)
            o=True
            if r+r1+1!=e:
                return f"eror"
            for i in args:
                x.append(i)
            for n,m in kwargs.items():
                x.append(m)
            print(x)
            for s in range(len(x)):
                    if not isinstance(x[s],list(l.values())[s]) :
                        o=False
            if o==True:
                p=func(*args,**kwargs)
                if isinstance(p,list(l.values())[-1]):
                    return p
                else:
                    return f"type error "
            else:
                return f"type error"
            print(o)
        return wrapper
    return decorator
@validate_type(a=int,b=int,c=int)
def add(j,k):
    return j+k
print(add(2,3,9))
print(add(5,2))
print(add(2,34))
print(add("12",12))
@validate_type(a=int,b=int,c=str,d=str,return1=str)
def mul(q,w,e,r):
    return f"{q},{w},{e},{r}"
print(mul(1,3,e="rez",r="sasa"))
print(mul(3,5,e="Ali",r="mmmm"))
