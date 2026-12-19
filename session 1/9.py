x="   Abbas mozI    "
c=x.strip()
i=0
while i<len(c):
    if c[i].isupper():
        print(c[i],"->",c[i].lower())
    elif c[i].isspace():
        pass
    else:
        print(c[i])
    i+=1 