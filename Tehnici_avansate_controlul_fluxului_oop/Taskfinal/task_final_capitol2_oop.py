import sales_operation as so

sales = {}
sales = {"Laptop" : 15 ,
"Mouse": 16 ,
"Keyboards": 85 ,
"Monitor": 500 ,
"USB cables": 200 }

    
so.verificare_date(sales)
so.quantity(sales)
so.min_max_of_solditems(sales)
print(sales)
so.get_product_in_sales('web camera',sales)

sales['Monitor'] = sales['Monitor'] + 5 
print(f'Lista actualizata cu numarul corect de monitoare este {sales}')

so.critice(sales)

