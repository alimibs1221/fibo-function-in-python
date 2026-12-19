file1=open("session14/file2.txt","r")
file2=open("session14/file6.txt","w")
a=file1.read()
b=a.strip()
i=0
while i<len(b):
    file2.write(f"{b[i]} \n")
    i+=1 
file1.close()
file2.close()