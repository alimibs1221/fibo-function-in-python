class Character:
    def __init__(self,money):
        self.__money=money
    def earn_money(self,amount):
        self.__money+=amount
    def show_money(self):
        return self.__money
class Police(Character):
    def __init__(self,money,position):
        self.position=position
        super().__init__(money)
    def earn_money(self,amount):
        super().earn_money(amount)
    def show_money(self):
        return super().show_money()
    def get_position(self):
        return self.position
class Gangester(Character):
    def __init__(self,money,gun):
        self.gun=gun
        super().__init__(money)
    def earn_money(self,amount):
        super().earn_money(amount)
    def show_money(self):
        return super().show_money()
    def get_gun(self):
        return self.gun
a=Character(177000)
x=a.earn_money(32400)
print(a.show_money())
b=Police(34000,"soldier")
y=b.earn_money(1200)
print(b.show_money())
print(b.get_position())
c=Gangester(2400,"AK47")
z=c.earn_money(240)
print(c.show_money())
print(c.get_gun())