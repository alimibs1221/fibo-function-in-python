from abc import ABC,abstractmethod
class Payment(ABC):
    def __init__(self,amount):
        self.amount=amount
    @abstractmethod
    def pay(self,at):
        self.amount+=at
        return self.amount
    def receipt(self):
        return f"paid {self.amount} via {self.__class__.__name__}"
class Creditcard(Payment):
    def __init__(self,amount,name):
        self.name=name
        super().__init__(amount)
    def pay(self,at):
        b=(self.amount+at)*2/100
        a= self.amount+at
        a-=b
        return a
    def receipt(self):
        return super().receipt()
class Paypal(Payment):
    def __init__(self,amount,id):
        self.id=id
        super().__init__(amount)
    def pay(self,at):
        b=(self.amount+at)*4/100
        a= self.amount+at
        a-=b
        return a
    def receipt(self):
        return super().receipt()
class Cash(Payment):
    def __init__(self,amount,money):
        self.money=money
        super().__init__(amount)
    def pay(self,at):
        return (super().pay(at))
        
    def receipt(self):
        return super().receipt()
# o1=Payment(120)
o2=Creditcard(100,"Ali")
print(o2.pay(102))
# print(o1.pay(10))
o3=Paypal(100,1212)
o4=Cash(100,20)
print(o3.pay(104))
print(o4.pay(100))
# print(o1.receipt())
print(o2.receipt())
print(o3.receipt())
print(o4.receipt())
