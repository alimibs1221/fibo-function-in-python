class Product:
    def __init__(self,name,profit_percent,price,stock_qty):
        self.name=name
        self.profit_percent=profit_percent
        self.price=price
        self.stock_qty=stock_qty
    def show_info(self):
        return f"{self.name} with {self.profit_percent} profit percent and {self.price} dolors"
    def calculate_price(self):
        return self.price*self.profit_percent+self.price
    def restock(self,count):
        self.stock_qty=count+self.stock_qty
        return self.stock_qty
    def buy(self,count):
        self.stock_qty=self.stock_qty-count
        return self.stock_qty
class DigitalProduct(Product):
    def __init__(self,name,profit_percent,price,stock_qty):
        self.download_count=0
        super().__init__(name,profit_percent,price,stock_qty)
    def download_counts(self):
        return self.download_count
    def download_file(self):
        self.download_count=self.download_count+1
class PhysicalProduct(Product):
    def __init__(self,name,profit_percent,price,stock_qty):
        self.delivery_count=0
        super().__init__(name,profit_percent,price,stock_qty)
    def delivery_counts(self):
        return self.delivery_count
    def delivery_product(self):
        self.delivery_count=self.delivery_count+1
c=Product("Cs2",0.2,10,20)
a=DigitalProduct("R6",0.5,12,11)
print(c.show_info())
print(c.calculate_price())
print(c.restock(5))
print(c.buy(6))
print(a.show_info())
a.download_file()
a.download_file()
print(a.download_counts())