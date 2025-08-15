

from abc import ABC , abstractmethod

class Person(ABC):
    
    def __init__(self,name,email,address):
        self.name = name
        self._email = email
        self._address = address
    
    def get_email(self):
        return self._email
    
    def set_email(self,new_email):
        if self._email != new_email:
            self._email = new_email
         
    def get_address(self):
        return self._address
    
    def set_address(self,new_address):
        if self._address != new_address:
            self._address = new_address
    
    def check_email(self):
        if not '@' in self._email :
            return False
        return True
    
    @abstractmethod
    def display_info(self):
        pass