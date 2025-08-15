

from Product import *

#clasa user
class User:

#constructorul prin care adaugam obiecte in clasa

    def __init__(self,name,username, phone, address,shopping_history):
        self.name = name
        self.username = username
        self.phone = phone
        self.address = address
        self.shopping_history = shopping_history
        
# metoda apelata care ne ajuta sa introducem manual obiecte in clasa
 
    @classmethod
    def create_inputs(cls):
        name =  str(input(" Name : "))
        username = str(input(" Email : "))
        phone = str(input(" Phone Number : "))
        address = str(input(" Address : "))
        shopping_history =[]
        return cls(name,username,phone,address,shopping_history)

#functie de verificare email
    
    def check_email(self):
        
        print(f'The email address for {self.name} is corect ? ')
        if not '@' in self.username: 
            print('No')
            return False
        else:
             print('Yes')
             return True
        
#functie de adaugare produse in lista shopping_history
    
    def add_product(self,product):
        self.shopping_history.append(product)
        return self.shopping_history

#functia de afisare a utilizatorului si produselor  

    def display_user(self):
        print(f"User name is : {self.name}")
        print("User shopping list:")
        for product in self.shopping_history:
            print(f" - {product}")

#functia care afisaza datele utilizatorului fara lista cumparaturi

    def display_user_model1(self):   
        print(f"User name is : {self.name}")
        print(f'User username is : {self.username}')
        print(f'User phone is : {self.phone}')
        print(f"User address is : {self.address}")
        print(f"User shopping list: {self.shopping_history}")    

# functia care va calcula cat a cheltuit fiecare client

    def total_spend(self):
        total = 0 
        for item in self.shopping_history:
            total += item.price 
        return total

    def __str__(self):
        return (f'User shopping history : {self.shopping_history}' )