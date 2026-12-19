class Player:
    def __init__(self,name,team,goals):
        self.name=name
        self.team=team
        self.__goals=goals
    def score_goal(self,s):
        self.__goals+=s
    def get_goals(self):
        return self.__goals
    def show_info(self):
        return f"{self.name} with {self.__goals} GOALS in {self.team} team"
class Goalkeeper(Player):
    def __init__(self,name,team,goals,saves):
        self.__saves=saves
        super().__init__(name,team,goals)
    def score_goal(self,s):
        super().score_goal(s)
    def get_goals(self):
        return super().get_goals()
    def show_info(self):
        return super().show_info()
    def save(self,sv):
        self.__saves+=sv
    def get_save(self):
        return self.__saves
class Forward(Player):
    def __init__(self,name,team,goals,dribls):
        self.__dribls=dribls
        super().__init__(name,team,goals)
    def score_goal(self,s):
        super().score_goal(s)
    def get_goals(self):
        return super().get_goals()
    def show_info(self):
        return super().show_info()
    def dribl(self,dr):
        self.__dribls+=dr
    def get_dribls(self):
        return self.__dribls
a=Player("Ali","Esteghlal",3)
print(a.show_info())
x=a.score_goal(5)
print(a.get_goals())
c=Goalkeeper("A","B",0,11)
print(c.show_info())
y=c.save(12)
print(c.get_save())
b=Forward("M","R",4,6)
print(b.show_info())
n=b.dribl(4)
print(b.get_dribls())

