

products = [
    {'name': 'Laptop', 'price': 85000, 'discount': True},
    {'name': 'Phone', 'price': 50000, 'discount': False},
    {'name': 'TV', 'price': 60000, 'discount': True},
    {'name': 'Camera', 'price': 25000, 'discount': False}
]
price_with_discount = list(filter(lambda x: x['discount']==True , products))
for product in price_with_discount:
    print(f"Produsul este {product['name']} si pretul este {product['price']}")


cities =[("New York",10001),
       ("Paris",75000),
       ("Moscow", 101000),
       ("Tokyo",100000)]

cities = sorted(cities,key=lambda x: x[1])
print(cities)


products = [
    {'name': 'Laptop', 'price': 50000},
    {'name': 'Phone', 'price': 30000},
    {'name': 'Tablet', 'price': 20000}
]

convert = map(lambda x :{'name': x['name'],'price': x['price']*1.2} , products)
for i in convert:
    print(f'Pretul pentru {i['name']} este acum {i['price']}')