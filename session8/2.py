def sib(name):
    def moz():
        print(name)
    return moz
x=sib("Ali")
x()