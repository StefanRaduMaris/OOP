


from Product import *
from Employee import *
from User import User


def list_verification(our_list):
    error_contor = 0
    for stuff in our_list:
        if isinstance(stuff, Product):
            try:
                if not isinstance(stuff.name,str): 
                    raise TypeError('Name must be a string')
                if not isinstance(stuff.price,(int,float)):
                    raise TypeError('Price must be a integer or a float number')
                elif stuff.price < 0 or stuff.price > 10000:
                    raise ValueError(f'The number should be positive and \
                                      less than 10000')
                if not isinstance(stuff.quantity,int) :
                    raise TypeError("Quantity should be a integer")
                elif stuff.quantity < 0 or stuff.quantity >1000:
                    raise ValueError(f'The quantity value should be positive and \
                                      less than 1000')
                if not isinstance(stuff.description,str):
                    raise ValueError('Description must be a string')
            except ValueError as ve:
                error_contor +=1
                print(f'Eroare : {ve}')
                print(f"Number of errors is : {error_contor}")
            except TypeError as te:
                error_contor +=1
                print(f'Eroare : {te}')
                print(f"Number of errors is : {error_contor}")
                 
        if isinstance(stuff,User): 
            try:
                if not isinstance(stuff.name,str): 
                    raise TypeError('Name must be string')
                if not isinstance(stuff.username,str):
                    raise TypeError('Username must be string')
                if not isinstance(stuff.phone,str) :
                    raise TypeError("Phone number must be a string")
                elif len(stuff.phone) < 10 :
                    raise ValueError('The string is too short')
                if not isinstance(stuff.address,str):
                    raise TypeError('Address must be string')
            except ValueError as ve:
                error_contor +=1
                print(f'Eroare : {ve}')
                print(f"Number of errors is : {error_contor}")
            except TypeError as te:
                error_contor +=1
                print(f'Eroare : {te}')
                print(f"Number of errors is : {error_contor}")
            
        elif isinstance(stuff,Employee):
            try:
                if not isinstance(stuff.name,str): 
                    raise TypeError('Name must be a string')
                if not isinstance(stuff.email,str):
                    raise TypeError('Email must be a string')
                if not isinstance(stuff.salary,int) :
                    raise TypeError("Salary should be a integer ")
                elif stuff.salary < 0 or stuff.salary >10000:
                    raise ValueError(f'The salary value should be a positive number \
                                       but less than 10000')
                if not isinstance(stuff.address,str):
                    raise ValueError('Address should be a string')
            except ValueError as ve:
                error_contor +=1
                print(f'Eroare : {ve}')
                print(f"Number of errors is : {error_contor}")
            except TypeError as te:
                error_contor +=1
                print(f'Eroare : {te}')
                print(f"Number of errors is : {error_contor}")
    return error_contor
    

