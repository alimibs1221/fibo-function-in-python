age=int(input("->"))
if age>18:
    q=input("daneshjoei?")
    if q=="yes":
        print("damet garm")
    elif q=="no":
        print("bro sarbazi")
    else:
        print("your input is not correct")
if age<=18:
    if age<=7:
        print("you are nini")
    elif age>7:
        print("you are student")