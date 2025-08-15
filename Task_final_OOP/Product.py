# Câmpuri:
# name (public), price (private), quantity (public), description (protected).
# Metode:
# check_quantity(self): Verifică dacă cantitatea de produse disponibile este mai mare de 10.


class Product():
    #constructor
    def __init__(self,name,price,quantity,description):
        self.name = name
        self.__price = price
        self.quantity = quantity
        self._description = description

    def get_price(self):
        return self.__price
    
    def set_price(self,new_price):
        if new_price > 0 and isinstance(new_price,(float,int)) :
            self.__price = new_price
        return self.__price

    def get_description(self):
        return self._description
    
    def set_description(self,new_description):
        if isinstance(new_description,str) and len(new_description) > 1 :
            self._description = new_description
        return self._description
    
    #verificam cantitate
    def check_quantity(self):
        return self.quantity > 10 

    def __str__(self):
        return f'Name : {self.name}   Price : {self.__price} '
    
    def __repr__(self):
        return self.__str__()
     


    
        