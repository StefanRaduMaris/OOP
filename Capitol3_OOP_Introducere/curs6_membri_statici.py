

class Employee :
    
    company_name='P&G'

    def __init__(self,name,position,salary):
        self.name=name
        self.position=position
        self.salary=salary

    def display(self):
        print(f"Our employee name : {self.name}")
        print(f'His position it is :{self.position}')
        print(f'His salary it is : {self.salary}')
        print(f"His working at {Employee.company_name}")

employe1=Employee('Fane','IT junior',4500)
employe2=Employee('Bobo','Electrician',3500)

employe1.display()
employe2.display()
