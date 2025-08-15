

# prod1='Laptop' 
# prod2="Mouse"
# prod3="TV"
# prod4='Monitor'
# prod5='Microfon'

# castig1 = 1200
# castig2 = 50
# castig3 = 600
# castig4 = 300
# castig5 = 100

# print(prod1,castig1)
# print(prod2,castig2)
# print(prod3,castig3)
# print(prod4,castig4)
# print(prod5,castig5)


# lista = ['+','-','*','int','str']
# lista_2 = ['int','str','list','float','double']

# print(lista)
# print(lista_2)

# products = ["Samsung Phone", "Laptop", "iPhone", "TV", "Headphones", "Camera", "Xiaomi Phone"]
# for product in products:
#     if "Phone" in product:
#         print(product)

# preturi = [23.99, 19.50, 55.00, 48.75, 102.00, 33.40, 12.30]
# preturi_sub50= [i for i in preturi if i<50]
# print(preturi_sub50)

products_on_sale = ("Laptop", "Phone", "TV")
new_category = ("Headphones", "Camera")

# Merging two tuples
all_products =  new_category +products_on_sale
print(all_products) # Outputs ("Laptop", "Phone", "TV", "Headphones", "Camera")