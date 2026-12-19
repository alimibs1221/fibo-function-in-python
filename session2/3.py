z=["Ali","Reza","Abbass","Hassan","Ahmad"]
for i,j in enumerate(z):
    if i%2==0:
        print(i+1,j)
i=0
while i<len(z):
    if i%2==0:
        print(i+1,z[i])
    i+=1
