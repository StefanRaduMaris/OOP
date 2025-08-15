

def verificare(our_list):
    try:
        for products,number_of_products in our_list.items():
            if products == '':
                raise ValueError('Produsul nu exista')
            if number_of_products < 0:
                raise ValueError('Cantitatea nu poate fii negativa')
            if not isinstance(number_of_products,int) :
                raise TypeError('Cantitatea trebuie sa fie un numar natural pozitiv')
            
    except ValueError as ve:
        print(f'Eroare : {ve} ')
    except TypeError as te:
        print(f'Eroare :{te}')

def verificare_min_max(our_list):
     try:
        for products,number_of_products in our_list.items():
            if number_of_products < 0:
                raise ValueError('Cantitatea e mai mica decat 0')
     except ValueError as ve:
         print(f'Eroare : {ve}')

def verificare_get_product_in_sales(our_list):
    try:
        for products,number_of_products in our_list.items():
            if number_of_products < 0:
                raise ValueError('Cantitatea nu poate fii negativa')
            if not isinstance(number_of_products,int) :
                raise TypeError('Cantitatea trebuie sa fie un numar natural pozitiv')
            
    except ValueError as ve:
        print(f'Eroare : {ve} ')
    except TypeError as te:
        print(f'Eroare :{te}')            

    