

class Product():

    def __init__(self,name,price,quantity):
        self.name = name
        self._price = price
        self.quantity = quantity

    def price_update(self,new_price):
        if new_price > 0:
            self._price = new_price
            return self._price
        else:
            return print('Numarul e mai mic decat 0')
    
    def __str__(self):
        return print(f'Produsul {self.name} are pretul {self._price} si cantitatea {self.quantity}')

p1 = Product('Laptop' , 1200 , 12)
p1.price_update(-1500)
p1.__str__()
