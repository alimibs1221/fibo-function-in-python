from abc import ABC,abstractmethod
from functools import wraps
def log_action(func):
    list1=[]
    @wraps(func)
    def wrapper(*args,**kwargs):
        try:
            a=func(*args,**kwargs)
            args[0].__class__.__name__
            print(f"func name:{func.__name__} || class name:{args[0].__class__.__name__} || status:OK")
            list1.append(f"func name:{func.__name__} || class name:{args[0].__class__.__name__} || status:OK")
            return a
        except:
            print(f"func name:{func.__name__} || class name:{args[0].__class__.__name__} || status:error")
            list1.append(f"func name:{func.__name__} || class name:{args[0].__class__.__name__} || status:error")
    return wrapper

class BaseEntity(ABC):
    # @log_action
    def __init__(self,id):
        self.__id=id
    # @log_action
    @property
    def id(self):
        return self.__id
    def get_id(self):
        return self.id
    @abstractmethod
    # @log_action
    def show_info(self):
        return self.id
    @abstractmethod
    # @log_action
    def get_summary(self):
        return f"{self.id}"
    # @log_action
    def validate_quantity(self,quantity):
        if  quantity>=0:
            return f"the quantity is correct"
        else:
            return "the quantity can not be negetive"
    # @log_action
    def format_money(self,amount):
        at=str(amount)
        l=""
        b=len(at)%3
        a1=len(at)
        if b!=0:
            l=at[:b]+","
        for i in range(b,len(at),3):
            l=l+at[i:i+3]
            if i+3<a1:
                l+=","
        return l 
    # @log_action
    def __str__(self):
        return self.id
class Product(BaseEntity):
    # @log_action
    def __init__(self,id,name,price,stuck):
        self.__name=name
        self.__price=price
        self.__stuck=stuck
        super().__init__(id)
    @property
    def price(self):
        return self.__price
    # @log_action
    def get_id(self):
        return super().get_id()
    # @log_action
    def show_info(self):
        return f"{self.__name} product it is just {self.__price} and we have {self.__stuck} of it"
    # @log_action
    def get_summary(self):
        return f"{self.id} is {self.__name} and it is {self.__price}"
    # @log_action
    def is_available(self,amount):
        if amount > self.__stuck:
            return False
        elif amount < 0 :
            return False
        else:
            return True
    @property
    # @log_action
    def stock(self):
        return self.__stuck
    @stock.setter
    # @log_action
    def stock(self,amount2):
        self.__stuck+=amount2
        return self.__stuck
    # @log_action
    def reduce_stuck(self,amouunt):
        if amouunt>0:
            self.stockstock-=amouunt
            return self.stock
        else:
            return f"the stuck is not available"
    # @log_action
    def increase_stuck(self,amount2):
        if amount2>0:
            self.stock+=amount2
            return self.stock
        else:
            return f"the stuck is not available"
    # @log_action
    def calculate_price(self,amount3):
        a=self.__price*amount3
        return a
    # @log_action
    def stock_lable(self):
        if self.__stuck>0:
            return self.__stuck
        else:
            return f"NONE"
    
    # @log_action
    def validate_quantity(self,quantity):
        return super().validate_quantity(quantity)
    # @log_action
    def format_money(self,amount):
        return super().format_money(amount)
    # @log_action
    def __str__(self):
        return f"{self.__name} product it is just {self.__price} and we have {self.__stuck} of it"
class DigitalProduct(Product):
    # @log_action
    def __init__(self,id,name,price,stock):
        super().__init__(id,name,price,stock)
    # @log_action
    def get_id(self):
        return super().get_id()
    # @log_action
    def show_info(self):
        return f"{self.__name} product it is just {self.__price} and we have {self.stock} of it"
    # @log_action
    def get_summary(self):
        return f"{self.__name} product it is just {self.__price} "
    # @log_action
    def is_available(self,amount):
        if amount > self.stock:
            return False
        elif amount < 0 :
            return False
        else:
            return True
    @property
    # @log_action
    def reduce_stuck(self):
        return self.stock
    @reduce_stuck.setter
    # @log_action
    def reduce_stuck(self,amouunt):
            a=self.stock-amouunt
            return a
    # @log_action
    def calculate_price(self,amount3):
        a=self.__price*amount3
        return a
    # @log_action
    def stock_lable(self):
        if self.stock>0:
            return self.stock
        else:
            return f"NONE"
    # @log_action
    def validate_quantity(self,quantity):
        return super().validate_quantity(quantity)
    # @log_action
    def format_money(self,amount):
        return super().format_money(amount)
    # @log_action
    def __str__(self):
        return f"{self.__name} product it is just {self.__price} and we have {self.stock} of it"
class ShoppingCart(BaseEntity):
    # @log_action
    def __init__(self,id):
        super().__init__(id)
        self.__shopping_cart=[]
    @property
    def shopping_cart(self):
        return self.__shopping_cart
 
    # @log_action
    def get_id(self):
        return super().get_id()
    # @log_action
    def show_info(self):
        return super().show_info()
    # @log_action
    def get_summary(self):
        return f"{self.id} and you have {list(self.shopping_cart)} items in your shopping cart"
    # @log_action
    def validate_quantity(self,quantity):
        if  quantity>=0:
            return f"the quantity is correct"
        else:
            return "the quantity can not be negetive"
    # @log_action
    def format_money(self,amount):
        at=str(amount)
        l=""
        b=len(at)%3
        a1=len(at)
        if b!=0:
            l=at[:b]+","
        for i in range(b,len(at),3):
            l=l+at[i:i+3]
            if i+3<a1:
                l+=","
        print(l)
        return l 
    # @log_action
    def __str__(self):
        return f"it is just  of it"
    # @log_action
    def add_product(self,product):
            self.shopping_cart.append(product)
            product.stock-=1
            return self.shopping_cart
    # @log_action
    def remove_product(self,product):
        if product in self.shopping_cart:
            self.shopping_cart.remove(product)
            product.stock+=1
            return f"{self.shopping_cart}"
        else:
            return f"product does not find"
    # @log_action
    def change_quantity(self,product,amount):
        if amount>product.stock:
            return f"nothing"
        elif amount<product.stock:
            self.shopping_cart.append(product)
            if amount>=product.stock:
                for i in range(amount):
                    self.shopping_cart.append(product)
                    product.stock-=amount
                print("nhfngf")
                return f"{product.stock} , {product}"
            elif amount==0:
                self.shopping_cart.pop(product)
                product.stock+=amount
                print("6555")
                return product.name
            else:
                return f"is not available"
    # @log_action
    def calculate_total(self):
        for u in self.shopping_cart:
            return u.price 
    # @log_action
    def show_cart(self):
        return "cart"
    # @log_action
    def clear_cart(self):
        print(self)
        print(self.shopping_cart)
        self.shopping_cart.clear()
    # @log_action
    def get_item(self):
        return f"-> {self.shopping_cart}"
    # @log_action
    def is_empty(self):
        #a=len(self.shopping_cart)
        if 1==0:
            return f"the shopping cart is empty"
        else:
            return f"you have things in your shopping cart"
    def format(self):
        print(self.shopping_cart)
        for i in self.shopping_cart:
            return self.format_money(i.price)
class Order(BaseEntity):
    # @log_action
    def __init__(self,id,order_id,customer_name,disscount_amount,order_status,shoppingcart):
        self.__order_id=order_id
        self.__customer_name=customer_name
        self.__disscount_amount=disscount_amount
        self.__order_status=order_status
        self.__order_items=[]
        self.shoppingcart=shoppingcart
        super().__init__(id)
    # @log_action
    def get_id(self):
        return super().get_id()
    # @log_action
    def show_info(self):
        return f"{self.__order_id},{self.__customer_name}the final price is {self.__final_amount},and uor order is in {self.__order_status}"
    # @log_action
    def get_summary(self):
        return f"{self.__order_id},{self.__order_status}"
    # @log_action
    def validate_quantity(self,quantity):
        if  quantity>=0:
            return f"the quantity is correct"
        else:
            return "the quantity can not be negetive"
    # @log_action
    def format_money(self,amount):
        at=str(amount)
        l=""
        b=len(at)%3
        a1=len(at)
        if b!=0:
            l=at[:b]+","
        for i in range(b,len(at),3):
            l=l+at[i:i+3]
            if i+3<a1:
                l+=","
        return l 
    def create_order(self):
        self.__order_items=self.shoppingcart.shopping_cart
    @property
    def amount1(self):
        sum=0
        for i in self.shoppingcart.shopping_cart:
            i=i.price
            sum+=i
    # @log_action
    def disscount_amount(self):
        if self.__disscount_amount==0:
            return self.__final_amount
        else:
            self.__final_amount*self.__disscount_amount/100
            return self.__final_amount
    def calculate_discount(self):
        if self.amount1<5000000:
            return f"no offer under 5 mil"
        elif 10000000<self.amount1>5000000:
            self.__final_amount=self.amount1*5/100
            return self.__final_amount
        elif self.amount1>10000000:
            self.__final_amount=self.amount1*12/100
            return self.__final_amount
    # @log_action
    def calculate_final_price(self):
        return f"the final amount is {self.__final_amount}"
    # @log_action
    def confrim_order(self):
        self.__order_status="confirmed"
        return f"your order is confirm"
    # @log_action
    def cancel_order(self):
        self.__order_items.clear()
        self.__order_status="cancelled"
        return f"your order is cancelled"
    # @log_action
    def show_order(self):
        return f"{self.__order_id},{self.__customer_name}the final price is {self.__final_amount},and uor order is in {self.__order_status}" 
    # @log_action
    def __str__(self):
        return f"{self.__order_id},{self.__customer_name}the final price is {self.__final_amount},and uor order is in {self.__order_status}"
o1=Product(12,"Mobile",12000,21)
op=Product(33,"coler",32000,57)
o2=DigitalProduct(42,"CS2",10,3)
o3=ShoppingCart(2121)
o4=Order(32,11,"Ali",0,"",o3)
print(o3.add_product(o1))
print(o3.add_product(o2))
print(o3.get_id())
print(o3.show_info())
print(o3.get_summary())
print(o3.validate_quantity(2))
print(o3.change_quantity(op,12))
print(o3.is_empty())
print(o3.format())
