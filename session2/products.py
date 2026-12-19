products = [
    {"name": "Laptop", "price": 1000, "count": 2},
    {"name": "Mouse", "price": 50, "count": 5},
    {"name": "Keyboard", "price": 80, "count": 3}
]
sum=0
big=0
m=""
for i in products:
    l=i.get("price")*i.get("count")
    print(l)
    sum+=l
    if big<l:
        big=l
        m=i.get("name")
print(big)
print(m)