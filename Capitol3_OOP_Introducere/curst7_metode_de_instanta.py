

class Product:
    
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price 
        self.quantity = quantity

    def t_price(self):
        total_price = self.price * self.quantity
        return total_price

    def display_product(self):
        print(f"Product name : {self.name}")
        print(f'Product price {self.price}')
        print(f'Product quantity {self.quantity}')
        print(f'Total price is : {self.t_price()}')

    def update_price(self,new_price):
        self.price = new_price

product1 = Product('Banana' , 1.7 ,400)
product1.display_product()
product1.update_price(34)
product1.display_product()