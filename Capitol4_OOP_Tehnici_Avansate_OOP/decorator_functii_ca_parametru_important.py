


# First called function 

def adunare(a,b):
    return (a+b)

o_alta_functie = adunare(17,18)

#O alta functie primeste adunare si se executa codul

#pot folosi numele functie ca un parametru adica nu follosesc paranteze practic functia devine o variabila

#Mod folosire

arata_in_terminal = print

arata_in_terminal('ce mai faci')

#functii ca parametru

def add(a,b):
    return a+b

def dif(a,b):
    return a-b

def multiply(a,b):
    return a*b

def div(a,b):
    return a/b 

def calculeaza(a,b,function):
    return function(a,b)

#programare functionala
print(calculeaza(9,8,multiply))

#decoratorul e o functie care primeste ca parametru o alta functie si returneaza o functie

def scad(a,b):
    return a-b


def decorator(func):
    return scad

#primesc numele decoratorului(numele este decorator vezi o linie mai sus)
# eu am pus return scad asa ca in loc de adunare avem scadere in decorator

@decorator
def adun(a,b):
    return a+b

print(adun(15,40))