

from Product import *
from Person import *
from User import *
from Employee import *

def data_validation_product(our_list):
    try:
        if not isinstance(our_list.name,str):
            raise TypeError('Name must be string with more then 1 caracter') 
        elif len(our_list.name) < 1:
            raise ValueError('Name of the product must have more letters')
        elif not isinstance (our_list.get_price(),(float,int)):
            raise TypeError ('Price must be a integer or a float number')
        elif not (0 < our_list.get_price() < 10000):
            raise ValueError('Price must be a positive number but not greater than 10000')
        elif not isinstance (our_list.quantity,(int)):
            raise TypeError('Quantity must be a natural number')
        elif not (0 < our_list.quantity < 10000):
            raise ValueError('Quantity must be a positive number but not greater than 10000')
        elif not isinstance(our_list.get_description(),str):
            raise TypeError('Description must be string with more then 1 caracter')
        elif len(our_list.get_description()) < 1:
            raise ValueError('Description of the product must have more letters') 
        return True
    except TypeError as te:
            print(f'Error : {te} ')
    except ValueError as ve :
            print(f'Error : {ve} ')
    return False
    
def data_validation_person(our_list):
    try:
        if not isinstance(our_list.name,str):
            raise ValueError('Name must be a string')
        elif len(our_list.name) < 1 :
            raise TypeError('Name must have more caracters')
        elif not isinstance(our_list.get_email(),str):
            raise ValueError('Email must be a string')  
        elif len(our_list.get_email()) < 1 :
            raise TypeError('Email must have more caracters')  
        elif not isinstance(our_list.get_address(),str):
            raise ValueError('Address must be a string')  
        elif len(our_list.get_address()) < 1 :
            raise TypeError('Address must have more caracters')  
        elif not isinstance(our_list.get_password(),str):
            raise ValueError('Password must be a string')  
        elif len(our_list.get_password()) < 1 :
            raise TypeError('Passwod must have more caracters') 
        return True
    except TypeError as te:
        print(f'Error : {te} ')
    except ValueError as ve :
        print(f'Error : {ve} ')
    return False

def data_validation_user(our_list):   
    if data_validation_person(our_list) == True:
        try:
            if not isinstance(our_list.phone,str) :
                raise TypeError('Phone number must be a string')
            elif not len(our_list.phone) > 9:
                raise ValueError('Phone number must have 10 caracters')
            return True
        except TypeError as te:
            print(f'Error : {te} ')
        except ValueError as ve :
            print(f'Error : {ve} ')

    return False

    
def data_validation_employee(our_list):
    if data_validation_person(our_list) == True:
        try:
            if not isinstance(our_list.get_salary(),(float,int)):
                raise TypeError('Salary must be a integer or a float number')
            elif our_list.get_salary() < 0 :
                raise ValueError('Salary must be a positive number')
            return True
        except TypeError as te:
            print(f'Error : {te} ')
        except ValueError as ve :
            print(f'Error : {ve} ')
        return False
    


            
