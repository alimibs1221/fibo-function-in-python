x={18:15,15:16,28:17,0:90,14:17}
b=0
c=0
for i,j in x.items():
    b+=i
    c+=j
print(c,b)
if (b-c)%2==0:
    print("sib")
else:
    print("moz")