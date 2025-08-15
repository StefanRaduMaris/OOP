

from Employee import *

class Intern(Employee):
    def __init__(self, name, email,project_assigment):
        super().__init__(name, email)
        self.prject_assigment = project_assigment
    
    def info_intern(self):
        return f'Name : {self._name} have the project {self.prject_assigment}'
    