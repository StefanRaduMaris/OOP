

from Order import *

class InStoreOrder(Order):
    
    def __init__(self,name,price):
        self.name = name
        self.price = price
        

    def calcualate_total(self):
        return self.price *1.2

    def send_confirmation(self):
        return f'The Product {self.name} is yours at the price {self.calcualate_total()}'