

from Person import *
from Product import *

class User(Person):
    def __init__(self, name, email, phone,address,):
        super().__init__(name, email, address)
        self.phone = phone
        self.shopping_history = []
    
    def get_phone(self):
        return self.phone
    
    def set_phone(self,phone):
        if not len(phone) == 10:
            return f'Wrong phone number' 
        self.phone = phone
        return self.phone

    def add_product(self,product):
        self.shopping_history.append(product) 
        
    
    def total_spent(self):
        total = 0
        for product in self.shopping_history:
            total =total + product.get_price()
        return print(f'The user spend : {total}')

    def __str__(self):
        return (f'Name : {self.name} \n'
                f'Email : {self._email} \n'
                f'Address : {self._address} \n'
                f'Phone : {self.phone} \n'
                f'Shopping hystory : {self.shopping_history}'
                )
        

    def display_info(self):
        print(f'Name : {self.name}     Contact : {self.phone}')

