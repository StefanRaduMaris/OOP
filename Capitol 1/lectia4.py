

def calculate_total_spent(dict):
    suma = 0
    # suma1 = 0
    # for i in customer:
    #     print(i['purchases'])
    #     for nume,pret in i["purchases"]:
    #         print(nume,pret)
    #         suma1 = suma1 + pret
    #     print(suma1)
    for customer in dict:
        print(f"Customer: {customer['first_name']} {customer['last_name']}")
        total_spent = [pret for item,pret in customer['purchases']]
        suma = sum(total_spent)        
        print(suma)
    


def total_items_purchased(dict):
    total = 0 
    for customer in dict:
        print(f"Customer: {customer['first_name']} {customer['last_name']} ")
        total_items = [item for item,pret in customer['purchases']]
        total = len(total_items)
        print(total)
    

def most_expensive_purchase(dict):
    for customer in dict:
        pret_max = 0
        produs_max = ""
        for produs, pret in customer["purchases"]:
            if pret > pret_max:
                pret_max = pret
                produs_max = produs
        print(f'''{customer['first_name']} {customer['last_name']} \n
              The most expensive purchases {produs_max} - {pret_max}''')



def generate(clienti): 
    calculate_total_spent(clienti)
    total_items_purchased(clienti)
    most_expensive_purchase(clienti)
    

customers = [
    {
        "first_name": "Emma",
        "last_name": "Smith",
        "purchases": [
            ("Laptop", 1200.0),
            ("Mouse", 50.0)
        ]
    },
    {
        "first_name": "Jamie",
        "last_name": "Lee",
        "purchases": [
            ("Smartphone", 800.0),
            ("Headphones", 100.0)
        ]
    },
    {
        "first_name": "Alex",
        "last_name": "Taylor",
        "purchases": [
            ("Tablet", 400.0),
            ("Keyboard", 60.0),
            ("Monitor", 300.0)
        ]
    }
]


generate(customers)



