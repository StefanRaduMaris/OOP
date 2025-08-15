# import builtins

# def type(x):
#     print(f'You entered x = {x}')

# type(5)

# total_sales = 1000

# def update_sales(new_sale):
#     global total_sales
#     total_sales += new_sale
#     # Error! This variable is local within the function

# update_sales(500)
# print(total_sales)

total_stock = 100


def add_to_total_stock(new_item):
    global total_stock
    total_stock += new_item
    print(f"Au fost adaugate {new_item} unitati in stock")
    return total_stock

def check_total_stock():
    global total_stock
    print("Valoarea curenta a lui total_stock este ",total_stock)

def order(quantity,product):
    global total_stock
    product_price = {
        'Mouse' : 50,
        'Keyboard':65,
        'Laptop':4000,
        'Tablet':500,
        'Phone':1500
        }
    if product not in product_price:
        print(f'Produsul {product} nu se afla in lista')
    else:
        if quantity > total_stock:
            print('Stock epuizat')
        else:
            if product in product_price:
                order_price = quantity * product_price[product]
                total_stock -= quantity
                print(f'''Cantitatea totala este acum {total_stock} \
            pretul comenzii a fost {order_price} si produsul cumparat a fost {product}''')
                    


add_to_total_stock(150)
check_total_stock()
order(2,"Phone")
order(120,'Tablet')
check_total_stock()
order(100,'Laptop')
order(400,'Batiste')
check_total_stock()

