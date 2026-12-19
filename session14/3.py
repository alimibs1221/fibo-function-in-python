file1=open("session14/file3.txt","r")
b=file1.read()
c=b.split("\n")
file2=open("session14/file5.txt","w")
for i in c:
    a=int(i)
    if a%2==0:
        file2.write(i)
file1.close()
file2.close()