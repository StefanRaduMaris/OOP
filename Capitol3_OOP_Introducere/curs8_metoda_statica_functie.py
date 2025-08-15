

class Employee:

    company_name = "Tech Pro"

    def __init__(self,name,position,salary):
        self.name = name
        self.position = position
        self.salary = salary
    
    @staticmethod
    def new_company(new_company_name):
        Employee.company_name = new_company_name
        return new_company_name

    def display(self):
        print(f"Our employee name : {self.name}")
        print(f'His position it is :{self.position}')
        print(f'His salary it is : {self.salary}')
        print(f"His working at {Employee.company_name}")


employe1=Employee('Fane','IT junior',4500)
employe2=Employee('Bobo','Electrician',3500)

employe1.display()
Employee.new_company("Saracia")
employe1.display()