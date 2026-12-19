def calculate_scale(*args,**kwargs):
    sum=0
    for i in args:
        sum+=i
    a=sum/len(args)
    return f"{kwargs.get('name')}  AVG score is  {a}"
x=calculate_scale(18,19,20,18,name="Ali")
print(x)