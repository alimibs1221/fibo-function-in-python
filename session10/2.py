from abc import ABC,abstractmethod
class Animal(ABC):
    def __init__(self,name,age):
        self.name=name
        self.age=age
    @abstractmethod
    def show_info(self):
        return self.name
class Dog(Animal):
    def __init__(self,name,age,rejon):
        self.rejon=rejon
        super().__init__(name,age)
    def show_info(self):
        return super().show_info()
a=Dog("r",12,"german")
print(a.show_info())
a2=Animal("AA",12)
print(a2.show_info())