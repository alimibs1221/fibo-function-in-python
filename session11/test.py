#o1=Product(12345,"saboon",120000,13)
#print(o1.show_info())
#print(o1.get_id())
#print(o1.get_summary("this is a good product"))
#print(o1.is_available())
#print(o1.reduce_stuck-3)
#print(o1.increase_stuck+1)
#print(o1.calculate_price(3))
#print(o1.validate_quantity(10))
#print(o1.format_money(100000000))
at=str(560543537437)
l=""
b=len(at)%3
a1=len(at)
if b!=0:
    l=at[:b]+","
for i in range(b,len(at),3):
    l=l+at[i:i+3]
    if i+3<a1:
        l+=","
print(l)