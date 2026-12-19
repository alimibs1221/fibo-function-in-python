def user_info(**kwargs):
    a=set()
    for i in kwargs.get('Books'):
        for m in i.values():
            a.add(m)
    return f"{kwargs.get("name")} books is {a}"
u=user_info(name="Ali",family="Hassani",
Books=[{"name":"dastan va ratan"},
{"name":"pinikio"},
{"name":"adat hay atomi"},
{"name":"pinikio"}])
print(u)