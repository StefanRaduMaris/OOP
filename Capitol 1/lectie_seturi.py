

# products_in_stock = {'Laptop','Tablet','Phone'}
# products_on_sale = {'Phone','Headphones','Laptop'}

# products_in_stock.remove('Laptop')
# products_on_sale.discard('Laptop')
# all_products = products_in_stock.union(products_on_sale)
# comun_list = products_in_stock.intersection(products_on_sale)
# dif_list = products_in_stock.difference(products_on_sale)

# print(all_products)
# print(comun_list)
# print(dif_list)

customers_2023 = {"Alice", "Bob", "Charlie", "David", "Eva", "Frank"}
customers_2024 = {"George", "Hannah", "Ivan", "Bob", "Eva", "Jack"}

clienti_noi = customers_2024.difference(customers_2023)
clienti_pierduti = customers_2023.difference(customers_2024)
print(f'Clientii noi sunt : {clienti_noi}')
print(f'Clientii pierduti : {clienti_pierduti}')