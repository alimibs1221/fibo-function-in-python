class Vehicle:
    def __init__(self,brand,modle,year):
        self.brand=brand
        self.modle=modle
        self.year=year
        self.start_point=None
        self.stop_point=None
    def start(self,start_point):
        self.start_point=start_point
        return start_point
    def stop(self,stop_point):
        self.stop_point=stop_point
        return stop_point
    def show_info(self):
        return f"{self.brand} the modle is -> {self.modle} , its for {self.year}"
    def drive(self):
        x=(self.start_point[0] - self.stop_point[0])**2
        y=(self.start_point[1] - self.stop_point[1])**2
        m=(x+y)**0.5
        a=int(m*1000)/1000
        return a
class Car(Vehicle):
    def __init__(self,brand,modle,year,door_counts):
        self.door_counts=door_counts
        super().__init__(brand,modle,year)
    def start(self,start_point):
        super().start(start_point)
        return start_point
    def stop(self,stop_point):
        super().stop(stop_point)
        return stop_point
    def show_info(self):
        return f"{self.brand} the modle is -> {self.modle} , its for {self.year}"
    def drive(self):
        return super().drive()
    def doors(self):
        return f"the {self.modle} has {self.door_counts} doors"
class Bus(Vehicle):
    def __init__(self,brand,modle,year,passengers_counts):
        self.passengers_counts=passengers_counts
        super().__init__(brand,modle,year)
    def start(self,start_point):
        super().start(start_point)
        return start_point
    def stop(self,stop_point):
        super().stop(stop_point)
        return stop_point
    def show_info(self):
        return f"{self.brand} the modle is -> {self.modle} , its for {self.year}"
    def drive(self):
        return super().drive()
    def passengers(self):
        return f"{self.modle} modle can have {self.passengers_counts} passengers"
class Truck(Vehicle):
    def __init__(self,brand,modle,year,weight):
        self.weight=weight
        super().__init__(brand,modle,year)
    def start(self,start_point):
        super().start(start_point)
        return start_point
    def stop(self,stop_point):
        super().stop(stop_point)
        return stop_point
    def show_info(self):
        return super().show_info()
    def drive(self):
        return super().drive()
    def max_weight(self):
        return f"{self.modle} max weight is {self.weight}"
a=Vehicle("Pride","111",1388)
print(a.start((15,7)))
print(a.stop((4,4)))
print(a.show_info())
print(a.drive())
b=Car("BMW","M5",2023,4)
print(b.start((11,13)))
print(b.stop((18,19)))
print(b.show_info())
print(b.drive())
print(b.doors())
c=Bus("benz","q12",1377,56)
print(c.start((2,20)))
print(c.stop((23,120)))
print(c.show_info())
print(c.drive())
print(c.passengers())
d=Truck("Benz","Khavar",1320,"1 ton")
print(d.start((11,43)))
print(d.stop((12,53)))
print(d.show_info())
print(d.drive())
print(d.max_weight())