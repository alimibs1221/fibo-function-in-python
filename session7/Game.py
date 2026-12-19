class Game:
    def __init__(self,title,genre,downloads):
        self.title=title
        self.genre=genre
        self.__downloads=downloads
    def download(self,dw):
        self.__downloads+=dw
    def get_download(self):
        return self.__downloads
    def show_info(self):
        return f"{self.title} , its {self.genre} with {self.__downloads} downloads "
class OnlineGame(Game):
    def __init__(self,title,genre,downloads,co_op):
        self.__co_op=co_op
        super().__init__(title,genre,downloads)
    def download(self,dw):
        super().download(dw)
    def get_download(self):
        return super().get_download()
    def show_info(self):
        return super().show_info()
    def Co_ops(self,cp):
        self.__co_op+=cp
    def get_coop(self):
        return self.__co_op
class OflineGame(Game):
    def __init__(self,title,genre,downloads,mods):
        self.__mods=mods
        super().__init__(title,genre,downloads)
    def download(self,dw):
        super().download(dw)
    def get_download(self):
        return super().get_download()
    def show_info(self):
        return super().show_info()
    def mod(self,md):
        self.__mods=md
    def get_mods(self):
        return self.__mods
a=Game("kiling zombie","open world",1200)
print(a.show_info())
x=a.download(24000)
print(a.get_download())
b=OnlineGame("R6","shoting",234000,1200)
print(b.show_info())
y=b.Co_ops(120)
print(b.get_coop())
c=OflineGame("GTA","Open world",1200000,43000)
print(c.show_info())
z=c.mod(329)
print(c.get_mods())
