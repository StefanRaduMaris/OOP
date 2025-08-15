

#clasa de produse
class Product:
    
#constructorul

    def __init__(self,name,price,quantity,description):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

#functia care verifica cantitatea produselor

    def check_quantity(self):
        print(f'Quantity for {self.name} is enough ?')
        if self.quantity < 10 :
            return False
        return True
    
#functia care afiseaza produsele

    def display_product(self):
        print(f"Product name : {self.name}")
        print(f'Product price : {self.price}')
        print(f'Product quantity : {self.quantity}')
        print(f'Product description : {self.description}')

    def __str__(self):
        return (f'Product name : {self.name} \n'
                f'Product price : {self.price} RON \n'
                f'Product quantity : {self.quantity} \n'
                f'Product description {self.description}' )
    
#metoda care ne ajuta sa implementam produse noi

    @classmethod
    def create_inputs(cls):
        name = str(input(' Name : '))
        price = float(input(' Price : '))
        quantity = int(input(" Quantity : "))
        description = str(input(' Product description : '))
        return cls(name,price,quantity,description)