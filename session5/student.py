class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def introduce(self):
        return f"My name is {self.name} and my score is {self.score}"
    def is_passed(self):
        if self.score>=10:
            return "passed"
        else:
            return "rejected"
s=[Student("Ali",17),Student("Reza",9),Student("Ahmad",17),Student("Alireza",2),Student("Ahmadreza",11)]
for i in s:
    print(i.introduce())
    print(i.is_passed())
