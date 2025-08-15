

from Employee import *

class DataAnalyst(Employee):
    def __init__(self, name, email,project_tool):
        super().__init__(name, email)
        self.project_tool = project_tool

    def send_email(self,subject, message):
        super().send_email(subject,message)
        print(f'{self.name} is using {self.project_tool}')