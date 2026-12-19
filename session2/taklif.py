x=[{"Ali":"name",18:"age"},{"Hassan":"name",15:"age"},{"Reza":"name",17:"age"}]
p=[]
d=dict()
for i in x:
    for n,m in i.items():
        d[m]=n
    print(d)
    p.append(d)   
print(p)
#refrence