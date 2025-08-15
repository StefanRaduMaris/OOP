def parcurgere_dictionar(our_dict):
    for date,date_persoana in enumerate(our_dict):
        print(date,date_persoana)


customer = {
  
}

customer1 = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "123-456-7890",
    "address": "123 Elm Street"
}
customer2 = {
    "name": "Jane Smith",
    "email": "jane.smith@example.com",
    "phone": "987-654-3210",
    "address": "456 Oak Avenue"
}
customer3 = {
    "name": "Juan Mith",
    "email": "juan.mith@example.com",
    "phone": "9866-654-3210",
    "address": "456 Tak Avenue"
}

customer=[customer1,customer2]
customer += [customer3]
#parcurgere_dictionar(customer)

for client in customer:
    
    for persoana in client:
        
        if persoana[0]=='Jane':
             persoana[1]=='Jane.bastana@yahoo.com'
print(customer)
