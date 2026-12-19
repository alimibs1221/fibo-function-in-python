class Car:
    def __init__(self,max_speed,brand,modle,price,color):
        self.max_speed=max_speed
        self.brand=brand
        self.modle=modle
        self.price=price
        self.color=color
    def car_info(self):
        return f"{self.color} {self.brand} {self.modle} with {self.max_speed} max speed is {self.price}"
    def car_speed(self,distance):
        a=distance//self.max_speed
        b=distance%self.max_speed
        c=b/self.max_speed
        m=c*60
        return f"hours={a} minutes={m}"
c1=Car(280,"BMW","M5",28000,"black")
c2=Car(300,"Benz","CLA250",30000,"white")
c3=Car(200,"peride","111",1000,"yellow")
print(c1.car_info())
print(c2.car_info())
print(c3.car_info())
print(c1.car_speed(6559))
print(c2.car_speed(665353))
print(c3.car_speed(90087))