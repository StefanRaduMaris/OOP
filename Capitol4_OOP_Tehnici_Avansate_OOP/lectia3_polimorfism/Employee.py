

class Employee():
    def __init__(self,name,email):
        self.name = name
        self.email = email

    def send_email(self,subject,message):
        print(f"Sending email to {self.email}")
        print(f"Subject: {subject}")
        print(f"Message: {message}")

    def __str__(self):
        return f'Name : {self.name}  Email : {self.email}'
    
    def employee_info(self):
        self.__str__()

