

from Employee import *

class ContractEmployee(Employee):
    def __init__(self, name, email, address, salary, working_hours,contract):
        super().__init__(name, email, address, salary)
        self._working_hours = working_hours
        self.contract = contract
        
    def display_info(self):
        return f'{super().display_info()} Contract Date : {self.contract}'