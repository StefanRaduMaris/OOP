

import random
class Employee:

    def __init__(self,name,email,salary,address):
        self.name = name 
        self.email = email
        self.salary = salary
        self.address = address

# metoda de introducere manuala a obiectelor in clasa

    @classmethod
    def create_inputs(cls):
        name =  str(input(" Name : "))
        email = str(input(" Email : "))
        salary = float(input(" Salary : "))
        address = str(input(" Adress : "))
        return cls(name,email,salary,address)
#verificam email
    def check_email(self):
        print(f'The email address for {self.name} is corect ? ')
        if not '@' in self.email: 
            print('No')
            return False
        else:
            print('Yes')
            return True

# marim salariul

    def increase_salary(self):
        percentage = random.randint(5,15)
        new_salary = self.salary + self.salary*percentage/100 
        print(f'The salary was : {self.salary}')
        print(f'the new salary it is :{new_salary}')
        self.salary=new_salary
        return self.salary
    
#afisam angajatii

    def display_employee(self):
        print(f"Employee name is : {self.name}")
        print(f'Employee email is : {self.email}')
        print(f'Employee salary is : {self.salary}')
        print(f"Employee address is : {self.address}")