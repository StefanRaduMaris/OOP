

from datetime import datetime

class comanda():
    def __init__(self,*produse):
        self.produse = list(produse)
        self.__create_date=datetime.now()

    @property
    def create_data(self):
        return self.__create_date
    
    def total(self):
        return sum([prod.price for prod in self.produse])
    
    def  __iadd__(self,produs):
        self.produse.append(produs)
        return self.produse