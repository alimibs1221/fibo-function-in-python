def Store_info(**kwargs):
    sum=0
    p=kwargs.get("products")
    for i in p:
        for n,m in i.items():
            if n=="price":
                sum+=m
        a=sum/len(i)
    return f"{kwargs.get("name")} products AVG is {a} "
st=Store_info(products=[{"name":"sib","price":18},{"name":"moz","price":19}],name="g2g")
print(st)
