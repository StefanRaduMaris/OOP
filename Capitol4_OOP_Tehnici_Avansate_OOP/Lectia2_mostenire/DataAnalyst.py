

from Employee import *

class DataAnalyst(Employee):
    
    def __init__(self, name, email,analyst_tools):
        super().__init__(name, email)
        self.analyst_tools = analyst_tools
    
    def analyst_info(self):
        return f'Name : {self._name} is using {self.analyst_tools} '
    