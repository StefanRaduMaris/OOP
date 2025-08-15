

from User import *

class StandardUser(User):
    def __init__(self, name, email, address, password, phone, shopping_history):
        super().__init__(name, email, address,password,phone, shopping_history)

    def __str__(self):
        return super().__str__()
    
    def discount(self):
        if self.total_spend() > 10000 :
            reducere = 10
        else:
            reducere = 5
        print(f'Clientul {self.name} are reducere de {reducere}% Total plata este : {self.total_spend() * reducere /100}')
