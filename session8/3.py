def add(number1,number2):
    def jam():
        print(number1+number2)
    return jam
x=add(2,3)
x()