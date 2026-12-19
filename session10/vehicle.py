from abc import ABC,abstractmethod
class Vehicle(ABC):
    def __init__(self,model,brand,speed):
        self.model=model
        self.brand=brand
        self.speed=speed
    @abstractmethod
    def start(self,cordination):
        return cordination
    @abstractmethod
    def stop(self,cordination):
        return cordination
    @abstractmethod
    def show_info(self):
        return f"{self.model} , {self.brand} can reach to {self.speed} km/h"
    @abstractmethod
    def accelerate(self,amount):
        self.speed+=amount
class Car(Vehicle):
    def __init__(self,model,brand,speed,doors):
        self.doors=doors
        super().__init__(model,brand,speed)
    def start(self,cordination):
        return super().start(cordination)
    def stop(self,cordination):
        return super().stop(cordination)
    def show_info(self):
        return super().show_info()
    def accelerate(self,amount):
        super().accelerate(amount)
class Motorcycle(Vehicle):
    def __init__(self,model,brand,speed,tiers):
        self.tiers=tiers
        super().__init__(model,brand,speed)
    def start(self,cordination):
        return super().start(cordination)
    def stop(self,cordination):
        return super().stop(cordination)
    def show_info(self):
        return super().show_info()
    def accelerate(self,amount):
        super().accelerate(amount)
o1=Vehicle("Volvo","2121",120)
