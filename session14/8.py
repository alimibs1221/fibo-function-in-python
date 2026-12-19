try:
    file=open("session14/file3.txt","r")
    print(file.read())
finally:
    file.close()