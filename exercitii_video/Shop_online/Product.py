

from abc import ABC , abstractmethod


class Product():
    __contor = 1000
    def __init__(self,name,price,description):
        self.__id = Product.__contor +1
        Product.__contor += 1 
        if len(name) > 2 and isinstance(name,str):
            self._name = name
        else :
            raise ValueError("The name should have at leat 3 caracters and to be a string")
        if isinstance(price,int) and price > 0 :
            self._price = price 
        else :
            raise ValueError ('The number must be a positive integer')

        if len(description) > 10 and isinstance(description,str):
            self._description = description
        else:
            raise ValueError('The description must be a string longer then 10 caracters')  



    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self,new_name):
        if len(new_name) > 2 and isinstance(new_name,str):
             self._name = new_name

    @property
    def price(self):
        return self._price
    
    @price.setter 
    def price(self,new_price):
        if isinstance(new_price,(float,int)) and new_price > 0 :
            self._price = new_price
    
    @property
    def description(self):
        return self._description
    
    @description.setter
    def description(self,new_description):
        if isinstance(new_description,str) and len(new_description)  > 10 : 
            self._description =new_description
    
    def __str__(self):
        return f'Id : {self.__id} , Name : {self._name} , Price {self._price} Ron \n Description : {self._description}'
    
    @abstractmethod
    def discount():
        pass