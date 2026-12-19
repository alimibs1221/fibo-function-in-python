class Employee:
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
    def introduce(self):
        return f"my name is {self.name} and I am {self.age} years old with "
    def work(self,job_name):
        return f"{job_name} is my job"
    def get_salary(self):
        return f"my salary is {self.salary}"
    def arrive(self,get_arrive):
        return f"I arrived at {get_arrive}"
    def leave(self,get_leave):
        return f"I left at {get_leave}"
class Teacher(Employee):
    def __init__(self,name,age,salary,course_names):
        self.course_names=course_names
        super().__init__(name,age,salary)
    def introduce(self):
        return f"my name is {self.name} and I am {self.age} years old "
    def work(self,job_name):
        return f"{job_name} is my job"
    def get_salary(self):
        return f"my salary is {self.salary}"
    def arrive(self,get_arrive):
        return f"I arrived at {get_arrive}"
    def leave(self,get_leave):
        return f"I left at {get_leave}"
    def course_name(self,course_names):
        return f"I teach {self.course_names}"
class Manager(Employee):
    def __init__(self,name,age,salary,department_level):
        self.department_level=department_level
        super().__init__(name,age,salary)
    def introduce(self):
        return f"my name is {self.name} and I am {self.age} years old "
    def work(self,job_name):
        return f"{job_name} is my job"
    def get_salary(self):
        return f"my salary is {self.salary}"
    def arrive(self,get_arrive):
        return f"I arrived at {get_arrive}"
    def leave(self,get_leave):
        return f"I left at {get_leave}" 
    def department(self,get_department):
        return f"my department level is {get_department}"
class Accountant(Employee):
    def __init__(self,name,age,salary,insurance):
        self.insurance=insurance
        super().__init__(name,age,salary)
    def introduce(self):
        return f"my name is {self.name} and I am {self.age} years old "
    def work(self,job_name):
        return f"{job_name} is my job"
    def get_salary(self):
        return f"my salary is {self.salary}"
    def arrive(self,get_arrive):
        return f"I arrived at {get_arrive}"
    def leave(self,get_leave):
        return f"I left at {get_leave}" 
    def insurance_code(self):
        return f"{self.insurance}"
a=Employee("Ali",20,"1200 p/m")
print(a.introduce())
print(a.work("teacher"))
print(a.get_salary())
print(a.arrive("12 am"))
print(a.leave("12 pm"))
b=Teacher("reza",21,"1350 p/m","math")
print(b.introduce())
print(b.work("teacher"))
print(b.get_salary())
print(b.arrive("12 am"))
print(b.leave("12 pm"))
print(b.course_name("math"))
c=Accountant("Afmad",43,"1200 p/m","12A9M")
print(c.introduce())
print(c.work("teacher"))
print(c.get_salary())
print(c.arrive("12 am"))
print(c.leave("12 pm"))
print(c.insurance_code())