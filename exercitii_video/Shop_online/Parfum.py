

from Product import *

class Parfum(Product):
    def __init__(self, name, price, description,cantitate:int):
        super().__init__(name, price, description)
        cantitate_minima = 25
        if isinstance(cantitate,int) and cantitate >= cantitate_minima :
            self._cantitate = cantitate
        else :
            raise ValueError (f'The quantity must be bigger than {cantitate_minima} ml')

    def discount(self):
       if self._cantitate > 100:
           self._price = self.price - self._price * 10 /100
           return self._price