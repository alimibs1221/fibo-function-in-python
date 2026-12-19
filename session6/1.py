class Student:
    def __init__(self,name,family):
        self.name=name
        self.family=family
    def show_student(self):
        return f"{self.name} {self.family}"
    def __str__(self):
        return f"{self.name} {self.family}"
    def __repr__(self):
        return f"{self.name} {self.family}"
s=Student("Ali","Mirzaei")
print(s.show_student())
print(s)