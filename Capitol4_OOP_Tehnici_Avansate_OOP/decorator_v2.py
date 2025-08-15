



def rezultat_frumos(funct):

    def o_alta_functie(a,b):
        return f'Functia {funct.__name__} operatorii {a} si {b} si rezultatul este: {funct(a,b)}'
   
    return o_alta_functie

@rezultat_frumos
def add(a,b):
    return a+b
@rezultat_frumos
def dif(a,b):
    return a-b
@rezultat_frumos
def multiply(a,b):
    return a*b
@rezultat_frumos
def div(a,b):
    return a/b 

print(add(2,3))
print(dif(100,43))
print(multiply(10,10))
print(div(99,43))