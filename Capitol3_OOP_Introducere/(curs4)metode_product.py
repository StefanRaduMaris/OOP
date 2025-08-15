


class Product:
    name = ""
    price = 0.0
    quantity = 0

    def Calculator(self,a,b):
        n = input("Alege semnul care va determina alegerea : (+,-,/,*) ")
        if n == '+':
            return a+b
        elif n == '-':
            return a-b
        elif n == '/':
            return a/b
        elif n == '*':
            return a*b
        else :
            print('Ai ales gresit')



item = Product()
res = item.Calculator(2,5)
print(res)