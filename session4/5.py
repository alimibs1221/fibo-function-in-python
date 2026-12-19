def flat(x):
    l=[]
    for i in x:
        if isinstance(i,list):
            l.extend(flat(i))
        else:
            l.append(i)
    return l
x=[2,3,[7,6,[9,6,81,8,[87]],[9,7,6],0]]
print(flat(x))