class Jungles:
    def __init__(self,name,age,tedad_rod):
        self.name=name
        self.age=age
        self.tedad_rod=tedad_rod
    def __str__(self):
        return f"{self.name} {self.age} {self.tedad_rod}"
class Tayga(Jungles):
    def __init__(self,name,age,tedad_rod,mizan_barandegi,tedad_faslkhosk):
        self.mizan_barandegi=mizan_barandegi
        self.tedad_faslkhosk=tedad_faslkhosk
        super().__init__(name,age,tedad_rod)
    def show_name(self):
        return f"{self.name} {self.age} {self.tedad_rod} {self.mizan_barandegi} {self.tedad_faslkhosk}"
class Rainforest(Jungles):
    def __init__(self,name,age,tedad_rod,mizan_barandegi,animal_type_count):
        self.mizan_barandegi=mizan_barandegi
        self.animal_type_count=animal_type_count
        super().__init__(name,age,tedad_rod)
    def __str__(self):
        return f"{super().__str__()},{self.animal_type_count}"
a=Jungles("sardar",20,1)
b=Tayga("g5",222,12,"120mL/y",0)
c=Rainforest("A6",16,23,"1500mL/y",1)
print(a)
print(b)
print(c)