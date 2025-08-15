
from queue import *
from Employee import *
from User import *
from Product import *
from excepti import *

#lista angajati
employees ={
    Employee('Sam Smith','sam.smith@yahoo.com','4170 Main Street',3000, 'password'),
    Employee('Miley Devroy','myley@gmail.com','410 Gibraltar Street',2000, 'password'),
    Employee('Maris Stefan','msr@yah','513 Independece',2500, 'password'),
    Employee('Mac Muk','muk@hsa','4162 Ilinois',3000, 'password'),
    Employee('Clau Nick', 'msasay@afkl','Bronx 1243 Street',4000, 'password')
}
#lista clienti
users = {
    User("John", "john_doe@example.com", "5555555555", "789 Pine St", 'password'),
    User("Jane", "jane_smith@example.com", "5551234567", "123 Oak St", 'password'),
    User("Buck", "buck@example.com", "3531565555", "722 Pinenut St", 'password'),
    User("Sam", "sam@example.com", "2141234127", "1235 BOak Street", 'password'),
    User("Stan", "stan@example.com", "1129114123", "1235 BOol Street", 'password')
}
#lista produse
products = [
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
]
e=list(employees)
e[2].checkin()
e[4].checkin()

for product in products:
    data_validation_product(product)
for employee in employees:
    data_validation_employee(employee)
for user in users:
    data_validation_user(user)

#adaugare utilizator nou
u = User('Cata','mar@mar','Adsldalfmafn2102','0732235653','pass')
if u.check_email() == True:
    users.add(u) 

#verificare functie login
persons = users.union(employees)
for person in persons:
    if person.check_login() == True :
        print(f'Persoana {person.name } s-a autentificat cu succes')
    else:
        print(f'Persoana {person.name} nu a reusit sa se autentifice')


#verificare adaugare produse
u = list(users)
print(u[2].add_product(products[2],2))
u[2].add_product(products[5],2)

e[2].checkout()

new_product = Product('Lampion',20,50,'Arde')
if data_validation_product(new_product) == True :
    products.append(new_product)
    print(products)

new_employee = Employee('Radu','fstabshk@djask','ahjafhaf', 1000, 'sdadfaf')
if data_validation_employee(new_employee) == True:
    employees.add(new_employee) 

new_user = User('Mimi','SADBHKA@jafjk','adhbfhabha','097891278100','fahbafkhbaskh')
if data_validation_user(new_user) == True:
    users.add(new_user)

e[4].checkout()

week_employee =max([employee for employee in employees if employee._working_hours > 0 ], key = lambda x : x._working_hours)
print(f'Congratulation {week_employee.name} \n'
      f'Your payment this month will be increse with 50% from {week_employee.get_salary()} \n'
      f'to {week_employee.increase_salary(50)}')
