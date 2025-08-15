

class Product():
    def __init__(self,name,price,quantity,description):
        self.name = name
        self.__price = price
        self.quantity = quantity
        self._description = description

    def get_price(self):
        return self.__price
    
    def set_price(self,price):
        if price > 0 :
            self.__price = price
        
    
    def get_description(self):
        return self._description
    
    def set_description(self,description):
        if len(description) != 0 :
            self._description = description
        return self._description
    
    def check_quantity(self):
        if not self.quantity >= 10 :
            return False
        return True

    def __str__(self):
        return (f'\nName : {self.name} \n'
                 f'Price : {self.__price} \n'
                 f'Quantity : {self.quantity} \n'
                 f'Description : {self._description}'
                
        )
    
    def display_info(self):
        print(f'Name : {self.name}  Price : {self.__price} ')
    
    def __repr__(self):
        return self.__str__()