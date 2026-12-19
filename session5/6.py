class Car:
    def __init__(self,max_speed,brand,modle,price,color):
        self.max_speed=max_speed
        self.brand=brand
        self.modle=modle
        self.price=price
        self.color=color
car1=Car(280,"BMW","M5",28000,"black")
car2=Car(300,"Benz","CLA250",30000,"white")
car3=Car(200,"peride","111",1000,"yellow")
print(f"{car1.color} {car1.brand} {car1.modle} with {car1.max_speed} max speed is {car1.price}")
print(f"{car3.color} {car3.brand} {car3.modle} with {car3.max_speed} max speed is {car3.price}")
print(f"{car2.color} {car2.brand} {car2.modle} with {car2.max_speed} max speed is {car2.price}")
