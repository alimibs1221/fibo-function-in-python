class Character:
    def __init__(self,name,level,hp):
        self.name=name
        self.level=level
        self.hp=hp
    def move(self,addres):
        return f"i move to {addres}"
    def attack(self,attack_id):
        return f"i attacked to {attack_id}"
    def show_status(self):
        return f"i am {self.name} with  {self.level} level  and {self.hp}  hp "
    def collect_item(self,item):
        return f"i collected {item}"
    def rest(self):
        self.hp=self.hp+10
        return self.hp
class Warrior(Character):
    def __init__(self,name,level,hp,sword_powers):
        self.sword_powers=sword_powers
        super().__init__(name,level,hp)
    def move(self,addres):
        return f"i move to {addres}"
    def attack(self,attack_id):
        return f"i attacked to {attack_id}"
    def show_status(self):
        return f"i am {self.name} with  {self.level} level  and {self.hp}  hp and also i am a warrior , my sword power is {self.sword_powers}"
    def collect_item(self,item):
        return f"i collected {item}"
    def rest(self):
        self.hp=self.hp+10
        return self.hp
    def sword_power(self):
        return f"my sword power is {self.sword_powers}"
class Mage(Character):
    def __init__(self,name,level,hp,magic_powers):
        self.magic_powers=magic_powers
        super().__init__(name,level,hp)
    def move(self,addres):
        return f"i move to {addres}"
    def attack(self,attack_id):
        return f"i attacked to {attack_id}"
    def show_status(self):
        return f"i am {self.name} with  {self.level} level  and {self.hp}  hp and also i am a mage ,my magic power is {self.magic_powers} "
    def collect_item(self,item):
        return f"i collected {item}"
    def rest(self):
        self.hp=self.hp+10
        return self.hp
    def magic_power(self):
        return f"{self.magic_powers} is my power"
class Archer(Character):
    def __init__(self,name,level,hp,arrow_counts):
        self.arrow_counts=arrow_counts
        super().__init__(name,level,hp)
    def move(self,addres):
        return f"i move to {addres}"
    def attack(self,attack_id):
        return f"i attacked to {attack_id}"
    def show_status(self):
        return f"i am {self.name} with  {self.level} level  and {self.hp}  hp and also i am an Archer ,i have {self.arrow_counts} arrows "
    def collect_item(self,item):
        return f"i collected {item}"
    def rest(self):
        self.hp=self.hp+10
        return self.hp
    def arrow_count(self):
        return f"i have {self.arrow_counts} arrows"
a=Character("ali_Mi211",149,90)
print(a.move("90N"))
print(a.attack("Pw233"))
print(a.collect_item("AK47"))
print(a.rest())
print(a.show_status())
e=Character("Mehdi99",26,45)
print(a.move("9N"))
print(a.attack("w23"))
print(a.collect_item("dlq"))
print(a.rest())
print(a.show_status())
b=Warrior("Mastang4211",10,56,240)
print(b.move("32S"))
print(b.attack("ali_Mi211"))
print(b.collect_item("smoke"))
print(b.rest())
print(b.sword_power())
print(b.show_status())
f=Warrior("alireza",8000,23,1500)
print(f.move("2S"))
print(f.attack("superman"))
print(f.collect_item("granade"))
print(f.rest())
print(f.sword_power())
print(f.show_status())
c=Mage("Rc21",111,36,"fireball")
print(c.move("21E"))
print(c.attack("superman:/"))
print(c.collect_item("mac10"))
print(c.rest())
print(c.magic_power())
print(c.show_status())
d=Archer("rm12",11,12,120)
print(d.move("2W"))
print(d.attack("batman:/"))
print(d.collect_item("arrows"))
print(d.rest())
print(d.arrow_count())
print(d.show_status())