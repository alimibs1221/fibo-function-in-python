class BankAccount:
    def __init__(self,name,number,balance):
        self.name=name
        self.number=number
        self.__balance=balance
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self,amount):
        self.__balance -=amount
        return self.__balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
    def withdraw(self,amount2):
        if amount2>0:
            if self.__balance>amount2:
                self.__balance=self.__balance-amount2
            else:
                print("mojoodi kafi nis")
            return
        else:
            print("amount is incorrect")    
        return
    def transfer(self,hesab,amount3):
        self.withdraw(amount3)
        hesab.deposit(amount3)
    def calculate_interest(self):
        amount4=0
        return amount4
    def apply_interest(self):
        self.__balance+=self.calculate_interest()
class SavingAccount(BankAccount):
    def __init__(self,name,number,balance,interest_peryear):
        self.interest_peryear=interest_peryear
        super().__init__(name,number,balance)
    def get_balance(self):
        return super().get_balance()
    def deposit(self,amount):
        super().deposit(amount)
    def withdraw(self,amount2):
        super().withdraw(amount2)
    def transfer(self,hesab,amount3):
        super().transfer(hesab,amount3)
    def calculate_interest(self):
        a=self.balance * self.interest_peryear /100
        return a
    def apply_interest(self):
        super().apply_interest()
b1=BankAccount("Ali","09201416002",12000000)
print(b1.balance)
b1.deposit(1000000)
b1.withdraw(5000000)
b2=BankAccount("Reza","09123245665",32000000)
b1.transfer(b2,2000000)
b1.calculate_interest()
b1.apply_interest()
print(b1.balance-3)
print(b1.balance)
b3=SavingAccount("Ali","09112413232",56000000,10)
b3.deposit(500000)
b3.withdraw(230000)
b3.transfer(b1,1000)
b3.calculate_interest()
b1.apply_interest()
print(b3.balance)
