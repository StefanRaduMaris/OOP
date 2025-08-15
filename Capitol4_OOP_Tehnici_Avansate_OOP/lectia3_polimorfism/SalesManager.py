

from Employee import *

class SalesManager(Employee):

    def __init__(self, name, email,sales_target):
        super().__init__(name, email)
        self.sales_target = sales_target

    def send_email(self,subject, message):
        super().send_email(subject,message) 
        print(f'Sales target is : {self.sales_target}')
        print(f'{self.name} is tracking sales towards the target of {self.sales_target}')

    def employee_info(self):
        super().employee_info() 
        print(f'Sales target is : {self.sales_target}')