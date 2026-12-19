class Bank:
    def __init__(self,salary,owner,createdat,amount):
        self.salary=salary
        self.owner=owner
        self.createdat=createdat
        self.__amount=amount
    def show_amount(self):
        return self.__amount
a=Bank(1200,"Ali",21,43000)
print(a.show_amount())
print(a.__amount)