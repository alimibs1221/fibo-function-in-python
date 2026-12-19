def user_info(*args,**kwargs):
    sum=0
    for i in args:
        sum=i**2+sum
    return sum
u=user_info(3,4,8,12,9,name="Ali",family="Abbasi")
print(u)