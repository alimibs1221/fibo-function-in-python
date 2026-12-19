x=[1,2,3,4,5,6,12]
for i in range(len(x)):
    print(i,x[i])
y=0
for i in x:
    print(y,i)
    y+=1
for i,j in enumerate(x):
    print(i,j)

print(enumerate(x).__repr__())