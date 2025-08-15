import exceptii_task_final as fv 


def quantity(our_list):       
    fv.verificare(our_list)     
    q = sum([number_of_products for products,number_of_products in our_list.items()])
    print(f'Cantitatea totala este :  ', q)


def min_max_of_solditems(our_list):
        most_sold = max(our_list,key=lambda x : our_list[x])
        less_sold = min(our_list,key=lambda x : our_list[x])
        print(f"Cel mai vandut produs este {most_sold}")
        print(f'Cea mai slaba vanzare este la produsul {less_sold}')
        fv.verificare_min_max(our_list)

def critice(our_list) :
    produse_critice = [products for products,number_of_products in our_list.items() \
                       if number_of_products <50]
    produse_critice1 = lambda x: {k for k, v in x.items() if v < 50}
    print(f'Produsele care fac parte din lista critica sunt {produse_critice1(our_list)}')

def verificare_date(our_list):
    x = [products for products,number_of_products in our_list.items() \
        if number_of_products < 0 or number_of_products > 100000 ]
    print(f"Avem probleme cu lista la produsele : {x}")
        
def get_product_in_sales(obj,our_list):
    if obj in our_list:
        print(f'Avem produsul si are cantitatea de {our_list[obj]}')
    else:
        x = int(input("Introduceti un cantitatea produsului "))
        try:
            if not x > 0 or not isinstance(x,int):
                raise TypeError('Cantitatea trebuie sa fie un numar natural pozitiv')
        except ValueError as ve:
            print(f'Eroare : {ve} ')
        fv.verificare_get_product_in_sales(our_list)    
        our_list[obj] = x
        print(our_list)

     
