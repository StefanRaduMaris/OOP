

class Product():

    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    @classmethod
    def create_from_input(cls):
        name = input(" Name :")
        price = input(" Price :") 
        quantity = input(" Quantity :")       
        return cls(name,price,quantity)
    
    def display_product(self):
        print(f"Product name : {self.name}")
        print(f'Product price {self.price}')
        print(f'Product quantity {self.quantity}')

product1=Product.create_from_input()
product1.display_product()
