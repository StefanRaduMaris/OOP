

from Employee import * 

class Freelancer(Employee):
    def __init__(self, name, email, address, salary, working_hours,nr_contracts):
        super().__init__(name, email, address, salary)
        self._working_hours = working_hours
        self.nr_contracts = nr_contracts

    def display_info(self):
        return (f'{super().display_info()} Number of Contract {['s' if self.nr_contracts > 1 else "" ]} {self.nr_contracts}')
    
