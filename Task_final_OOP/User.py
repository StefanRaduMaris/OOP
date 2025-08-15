# 4. Creați o clasă User care moștenește Person
# Câmpuri:
# phone (public): Numărul de telefon al utilizatorului.
# shopping_history (public): Dicționarul cu produse și cantități.
# Metode:
# add_product(self, product, quantity): Adaugă produsul în istoricul achizițiilor.
# total_spent(self): Calculează suma totală de bani cheltuită.
# Implementați display_info(self).

from Person import * 
from Product import *

class User(Person):

    #constructor user
    def __init__(self, name, email, address, phone,password):
        super().__init__(name,email,address,password)
        self.phone = phone
        self.shopping_history = []
    
    #afisare User si shopping hystory
    def __str__(self):
        msj = f'{super().__str__()} Phone : {self.phone} \n Shopping history : \n '
        for item in self.shopping_history:
            product,quantity = item 
            msj += f'{product}  Quantity : {quantity} \n '
        msj += f'Total spend :{self.total_spend()} \n'
        return msj

    #metoda de a adauga produse
    def add_product(self,product,quantity):
        if quantity > 0 and product.quantity > quantity: 
            self.shopping_history.append((product,quantity))
            product.quantity -= quantity
        return self.shopping_history
    
    #metoda ce ne calculeaza totalul cheltuit
    def total_spend(self):
        total = 0 
        for product,quantity in self.shopping_history:
            total += quantity * product.get_price()
        return total
    
    # folosim metoda abstracta
    def display_info(self):
        return super().display_info()
    
     