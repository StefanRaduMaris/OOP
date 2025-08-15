

from Person import *

class Employee(Person):
    def __init__(self,name,email,address,salary):
        super().__init__(name,email,address)
        self.__salary = salary

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,salary):
        if salary > 0:
            self.__salary = salary
        return self.__salary 
    
    def increase_salary(self,percent):
        self.__salary = self.__salary * (percent/100)
        return self.__salary

    def __str__(self):
         return (f'Name : {self.name} \n'
               f'Email : {self._email} \n'
               f'Address : {self._address}\n'
               f'Salary : {self.__salary}')        

    def display_info(self):
        print(f'Name : {self.name} Contact : {self._email}')
       
    

