# Câmpuri:
# name (public): Numele persoanei.
# email (protected): E-mailul persoanei.
# password (private): Parola de logare.
# address (protected): Adresa persoanei.
# login (private): Câmp boolean care indică dacă persoana este autentificată.
# Metode:
# __init__(self, name, email, address): Constructor pentru inițializare.
# check_email(self): Verifică valabilitatea adresei de e-mail.
# check_login(self, email, password): Verifică valabilitatea datelor, iar dacă sunt bune, autentificarea este reușită.
# Metoda abstractă display_info(self): Declarați o metodă care va fi implementată în clase derivate.

from abc import ABC,abstractmethod 

class Person(ABC):

#constructor pentru clasa Person
    def __init__(self,name,email,address, password):
        self.name = name
        self._email = email
        self._address = address
        self.__password = password
        self.__login = False
# Get si set pt email
    def get_email(self):
        return self._email
    
    def set_email(self,new_email):
        if isinstance(new_email,str) and len(new_email)>1 :
            self._email = new_email
        return new_email
#get si set pt parola
    def get_password(self):
        return self.__password
    
    def set_password(self,new_password):
        if isinstance(new_password,str) and len(new_password)>1 :
            self.__password = new_password
        return new_password
#get si set pt login
    def get_login(self):
        return self.__login
    
    def set_login(self,new_login):
        if isinstance(new_login,bool):
            self.__login = new_login
        return self.__login 
#get si set pt adresa
    def get_address(self):
        return self._address

    def set_address(self,new_address):
        if isinstance(new_address,str)and len(new_address) > 1:
            self._address = new_address
        return self._address

#metoda afisare obiect
    def __str__(self):
        return f'Name : {self.name}  Email : {self._email} \n Address : {self._address}'
#metoda de verificare email
    def check_email(self):
        return  '@' in self._email
          
#metoda verificare login
    def check_login(self):
        if self.check_email() == True:
            if isinstance(self.__password,str) and len(self.__password) >1 :
                return True 
        return False
#proprietate pt a face clasa abstarcta
    @abstractmethod
    def display_info(self):
        pass

