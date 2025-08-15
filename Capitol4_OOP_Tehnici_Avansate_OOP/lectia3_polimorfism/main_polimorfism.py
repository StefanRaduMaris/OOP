

from Employee import *
from SalesManager import *
from DataAnalyst import *
from Intern import *
from MarketingManager import *

# Crearea instanţelor
alice = SalesManager("Alice", "alice@brightsales.com", 100000)
bob = DataAnalyst("Bob", "bob@brightsales.com", "Python")
charlie = Intern("Charlie", "charlie@brightsales.com", "Market Research")
bob = MarketingManager("Bob", "bob@marketing.com", 50000)

# Testarea metodei
print("SalesManager:")
alice.send_email("Monthly Report", "Please find the attached sales report.")


print("\nDataAnalyst:")
bob.send_email("Data Analysis", "The data analysis report is ready.")


print("\nIntern:")
charlie.send_email("Project Update", "The project is progressing well.")

print("MarketingManager:")
bob.employee_info()
bob.send_email("Campaign Update", "The new campaign is live!")