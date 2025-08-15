

from Employee import *

class Intern(Employee):
    def __init__(self, name, email,project_assigment):
        super().__init__(name, email)
        self.project_assigment = project_assigment

    def send_email(self,subject, message):
        super().send_email(subject,message)
        print(f'{self.name} have this project {self.project_assigment}')