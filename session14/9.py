class Sib:
    def __init__(self,filename,filemode):
        self.filename=filename
        self.filemode=filemode
        self.file=None
    def __enter__(self):
        self.file=open(self.filename,self.filemode)
        return self.file
    def __exit__(self,exc_type,exc_value,traceback):
        if self.file:
            print(exc_type)
            print(exc_value)
            print(traceback)
            self.file.close()
        return True
with Sib("session14/file8.txt","w") as f:
    f.write("Ali")
print("salam")
print(type("ds"))
