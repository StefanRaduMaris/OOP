

from OnlineProducts import *

class DigitalProducts(OnlineProducts):

    def __init__(self, name, price, file_size):
        self.name = name
        self.price = price
        self.file_size = file_size

    def calculate_discount(self):
        return self.price * 0.10  # 10% reducere la produsele digitale

    def display_details(self):
        print(f"Digital Product: {self.name}, Price: ${self.price}, File Size: {self.file_size}MB")