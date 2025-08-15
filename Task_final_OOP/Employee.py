# Câmpuri:
# salary (private): Salariul angajatului.
# working_hours (protected): Programul de lucru.
# Metode:
# increase_salary(self, percentage): Crește salariul cu un anumit procent.
# checkin(self): Înregistrează începutul orelor de lucru.
# checkout(self): Înregistrează sfârșitul orelor de lucru și adaugă ore în working_hours.

from random import *
from Person import *
from datetime import *

class Employee(Person):
    #constructor
    def __init__(self, name, email, address, salary, password):
        super().__init__(name, email, address, password)
        self.__salary = salary
        self._working_hours = 0
        self.check_in = None


    def __str__(self):
        return super().__str__()
    
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        if isinstance(new_salary,(float,int)):
            self.__salary = new_salary
        return self.__salary
    
    def get_working_hours(self):
        return self._working_hours
    
    def set_working_hours(self,new_working_hours):
        if isinstance(new_working_hours,(float,int)):
            self._working_hours = new_working_hours
        return self._working_hours

    # metoda pt a mari salariul
    def increase_salary(self,percent):
        self.__salary = self.__salary + self.__salary * percent /100
        return self.__salary        

    # metoda prin care verificam daca angajatul s-a logat si punem intr-o variabila data si ora la care s-a logat 
    def checkin(self):
        if self.check_login() == True :
            self.check_in = datetime.now()
        return self.check_in        

    # metoda care calculeaza minutele lucrate
    def checkout(self):
        if not self.check_in == None :
            check_out_time = datetime.now()
            work_time =  check_out_time - self.check_in
            self._working_hours += work_time.total_seconds() / 60
            self.check_in = None
        return self._working_hours

    def display_info(self):
        return super().display_info()
 