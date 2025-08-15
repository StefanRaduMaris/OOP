
import random
from Product import *
from Employee import *
from User import *
from Exceptii import *

#lista angajati
employees =[
    Employee('Sam Smith','sam.smith@yahoo.com',3000,'4170 Main Street'),
    Employee('Miley Devroy','myleygmail.com',2000,'410 Gibraltar Street')
]
#lista clienti
users = [
    User("John", "john_doe@example.com", "555-555-5555", "789 Pine St",[]),
    User("Jane", "jane_smithexample.com", "555-123-4567", "123 Oak St",[])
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

#verificam daca listele au errori 
if list_verification(users)>0 or list_verification(products)>0 or list_verification(employees)>0:
    print("The values from list have mistakes,check the error")
else:
    #daca nu au erori intrebam daca vrem sa adaugam angajati in lista
    print('We don`t have errors in the list')
    extra_employee = str(input("Do you want to add an extra employee ? y/n "))
    if extra_employee == 'y':
    # Daca da ii introducem si afisam lista
        employees.append(Employee.create_inputs())
        for person in employees:
            person.display_employee()
    else:
    # daca nu vedem daca vrem sa marim salariul angajatilor acutai
        increase_salary_for_employee = str(input('Do you want to increase the salary ? y/n '))
        if increase_salary_for_employee == 'y':
            #daca da verificam daca au emailul corect si le marim salariu
            for person in employees:
                if person.check_email():
                    person.increase_salary()
        else:
        #daca nu doar afisam lista angajatilor
            for person in employees:
                person.display_employee()
    #intrebam daca dorm sa marim lista clientilor
    extra_customer = str(input("Do you want to add new customer ? y/n "))
    if extra_customer == 'y':
        #daca da ii adaugam in lista si ii afisam
        users.append(User.create_inputs())
        for customer in users:
            customer.display_user_model1()
    else:
        #daca nu verificam daca au produse in cos si daca au mailul corect
        for customer in users :
            if customer.shopping_history == [] and customer.check_email():
            #daca nu au produse adaugam un numar randome de produse si calculam pretul total
                x = random.randint(1,3)
                for i in range(x):
                    customer.add_product(random.choice(products))
            customer.display_user()
            print(f'Customer {customer.name} spend {customer.total_spend()}')

        
    
