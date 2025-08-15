

def quantity(our_list):

    q = sum([number_of_products for products,number_of_products  in our_list.items()])
    print(f'Cantitatea totala este :  ', q)

def most_sell(our_list):

    most_sold_product = max(our_list,key=our_list.get)
    print('Produsul cel mai vandut este : ',most_sold_product)
        
def min_sell(our_list):

    less_sold_product = min(our_list,key=our_list.get)
    print('Produsul cu cele mai putine vanzari este :',less_sold_product)

def critice(our_list) :
    produse_critice = [products for products,number_of_products in our_list.items() \
                       if number_of_products <50]
    print(f'Produsele care fac parte din lista critica sunt {produse_critice}')

def verificare_date(our_list):
    x = [products for products,number_of_products in our_list.items() \
        if number_of_products < 0 ]
    print(f"Avem probleme cu lista la produsele : {x}")
        



sales = {}
sales = {"Laptop" : 15 ,
"Mouse": 150 ,
"Keyboards": 85 ,
"Monitor": 30 ,
"USB cables": 200 }

    
verificare_date(sales)
quantity(sales)
most_sell(sales)
min_sell(sales)
print(sales)

if 'Web camera' in sales:
    print(sales['Web camera'])
else:
    print('Nu exista acest produs dar se adauga acum')
    sales['Web camera'] = 5
print(sales)

sales['Monitor'] = sales['Monitor'] + 5 
print(f'Lista actualizata cu numarul corect de monitoare este {sales}')

critice(sales)

