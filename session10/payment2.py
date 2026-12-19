from abc import ABC,abstractmethod
class Payment(ABC):
    def __init__(self,amount):
        self.amount=amount
    @abstractmethod
    def pay(self,at):
        if at>0:
            self.amount+=at
            return self.amount
        else:
            return f"eror"
    def show_receipt(self):
         return f"paid {self.amount}"
class CardPayment(Payment):
    def __init__(self,amount,id):
        self.id=id
        super().__init__(amount)
    def pay(self,at):
        if at>0:
            self.amount+=at-1
            return self.amount
        else:
            return f"eror"
    def show_receipt(self):
         return super().show_receipt()
class WalletPayment(Payment):
    def __init__(self,amount,ttr):
        self.ttr4=ttr
        super().__init__(amount)
    def pay(self,at):
        if at>0:
            self.amount+=at+12
            return self.amount
        else:
            return f"eror"
    def show_receipt(self):
         return super().show_receipt()
o2=CardPayment(100,12)
print(o2.pay(10))
o3=WalletPayment(100,112)
print(o3.pay(12))