





class Product:
    name = ""
    price = 0.0
    quantity = 0

    def __init__(self,name,surname,email):
        self.name=name
        self.surname=surname
        self.email=email

    def Calculator(self,a,b):
        n = input("Alege semnul care va determina alegerea : (+,-,/,*) ")
        if n == '+':
            return a+b
        elif n == '-':
            return a-b
        elif n == '/':
            return a/b
        elif n == '*':
            return a*b
        else :
            print('Ai ales gresit')
    def dispaly_user(self):
        return print(f"Numele : {self.name} \
                     Prenumele : {self.surname} \
                     Adresa de email : {self.email}")


user1 = Product('ana','joaca','anajoaca@yahoo')
user2 = Product('Mirel','Albinosul','jala@moare')

user1.dispaly_user()
user2.dispaly_user()