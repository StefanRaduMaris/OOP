

from OnlineProducts import *

class PhysicalProducts(OnlineProducts):

    def __init__(self, name, price, weight):
        self.name = name
        self.price = price
        self.weight = weight

    def calculate_discount(self):
        return self.price * 0.05  # 5% reducere la produsele fizice

    def display_details(self):
        print(f"Physical Product: {self.name}, Price: ${self.price}, Weight: {self.weight}kg")