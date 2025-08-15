

from Product import *
from Parfum import *
from Comanda import *
try :
    p1 = Product('Ardei', 2,'Rosu Gras Verde ')
    print(p1)
except:
    print('We can`t create the product')
p2 = Product('Plapuma', 50 , '2000x2000 lunga calda ')
p3 = Product('Salatica',14,'Cu rosii,castraveti,masline')

p = Parfum("dior",400 , 'Poate contine parfum',101)
# print(p)
# print(p.discount())

c = comanda(p,p)
# print(c.total())
c.__iadd__(c)
print(c.total())