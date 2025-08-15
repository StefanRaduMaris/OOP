

from Employee import *

class MarketingManager(Employee):
    def __init__(self, name, email,campain_budget):
        super().__init__(name, email)
        self.campain_budget = campain_budget

    def send_email(self, subject, message):
        super().send_email(subject, message)
        print(f'Campain budget is : {self.campain_budget}')