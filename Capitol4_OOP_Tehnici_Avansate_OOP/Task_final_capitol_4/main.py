

from Employee import *
from User import *
from Product import *
from random import *

#lista angajati
employees =[
    Employee('Sam Smith','sam.smith@yahoo.com','4170 Main Street',3000),
    Employee('Miley Devroy','myleygmail.com','410 Gibraltar Street',2000),
    Employee('Maris Stefan','msr@yah','513 Independece',2500),
    Employee('Mac Muk','muk@hsa','4162 Ilinois',3000),
    Employee('Clau Nick', 'msasay@afkl','Bronx 1243 Street',4000)
]    
#lista clienti
users = [
    User("John", "john_doe@example.com", "555-555-5555", "789 Pine St"),
    User("Jane", "jane_smithexample.com", "555-123-4567", "123 Oak St"),
    User("Buck", "buck@example.com", "353-156-5555", "722 Pinenut St"),
    User("Sam", "sam@example.com", "214-123-4127", "1235 BOak Street"),
    User("Stan", "stan@example.com", "112-911-4123", "1235 BOol Street")
]
#lista produse
products = (
    Product('Laptop', 4500, 12, "Black"),
    Product('Tablet', 500, 20, 'Display 14"'),
    Product('Mouse', 99, 100, 'Extra Small'),
    Product('Pan', 75, 55, 'Black Iron'),
    Product('Cooler', 2000, 9, 'Big space'),
    Product('Heater', 8000, 4, 'For cold days'),
    Product('Chair', 120, 150, 'Wood'), 
    Product('Table', 300, 40, 'Iron'),
    Product('Toy Car', 55, 250, 'Race car'),
    Product('Decoration', 600, 400, 'a lot of flowers'),
    Product('Umbrela', 65, 80,'For rainy days')
)


# for user in users:
#     if user.shopping_history ==[]:
#         for product in range(3):
#             random_prod = randint(0,len(products)-1)
#             user.add_product(products[random_prod])

# for user in users:
#     print(user.name)
#     print(user.shopping_history)
#     user.total_spent()

# for person in employees + users:
#     person.display_info()

products[5].set_price(-500)
print(products[5].get_price())
products[5].set_price(6000)
print(products[5].get_price())

print(employees[3].get_salary())
employees[3].set_salary(-300)
print(employees[3].get_salary())
employees[3].set_salary(600)
print(employees[3].get_salary())


employees[3].display_info()
users[4].display_info()
products[5].display_info()