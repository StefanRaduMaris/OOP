

class User():

    def __init__(self,name,age,balance):
        self.__name = name
        self.__age = age
        self.__balance = balance

    def set_age(self,new_age):
        if new_age > 0 :
            self.__age = new_age
        else:
            print('Varsta nu poate fi negativa')
    
    def get_age(self):
        return print(f'{self.__age}')
    
    def add_balance(self,amount):
        if amount > 0:
            self.__balance +=amount
        return self.__balance
    
    def withdraw_balance(self,amount):
        if 0 < amount < self.__balance :
            self.__balance -= amount
        else:
            print(f'Suma retrasa este prea mare')
        return self.__balance
    
    def __str__(self):
        return print(f'Numele : {self.__name} varsta : {self.__age} balance is : {self.__balance}')

    def display_user_info(self):
        self.__str__()

u1 = User('Tomi',44,12000)
u1.set_age(39)
u1.withdraw_balance(4000)
u1.display_user_info()