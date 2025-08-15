

class Employee():

    def __init__(self,name,email):
        self._name = name
        self._email = email
    
    def __str__(self):
        return f'Name : {self._name}  email : {self._email}'
    
    def employee_info(self):
        self.__str__()
        
