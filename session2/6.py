x=[{"name":"Ali","family":"Rezaei","scores":[12,3,5,9,7]},
{"name":"Hassan","family":"Ahmady","scores":[12,8,15,20,5]},
{"name":"Reza","family":"Alinia","scores":[14,6,12,7,1]},
{"name":"Ahmad","family":"Hassani","scores":[16,4,17,18,15]}]
for i in x:
    for n,m in i.items():
        a=0
    b=len(m)
    print(m)
    for s in m:
        a=a+s
    a=a/b
    if a<10:
        print(i.get('name'),i.get('family'),"AVG:",a,"failed")
    elif a>=10:
        print(i.get('name'),i.get('family'),"AVG:",a,"succeed")
