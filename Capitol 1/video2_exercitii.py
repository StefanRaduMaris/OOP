

# #render

# # def render(width,height):
# #     print('#'*width)
# #     for i in range(height-2):
# #         print("#"+" "*(height-2)+'#')
# #     print('#'*width)
    
# # render(9,3)

# def render(x=10,y=10):
#     string = ""
#     for i in range(x):
#         for j in range(y):
#             if i == 0 or i == (x-1) or j == 0 or j == (y-1):
#                 string +="#"
#             else:
#                 string +=" "
#         string += '\n'
#     print(string)

    
# render(5,6)

# #sortare buble

# def sortare(*valori):
#     lista_sortata = []
#     for cuv in valori:
#         for cuv_existent in lista_sortata:
#             if cuv < cuv_existent:
#                 lista_sortata.insert(lista_sortata.index(cuv_existent),cuv)
#                 break
#         else :
#             lista_sortata.append(cuv)
   
#     return lista_sortata
    
# lista1 = ['white','brown','blue','fucsia','purple']
# print(sortare('white','brown','blue','fucsia','purple'))


# #clase prima vedere

# import math

# class Cerc:
#     def __init__(self,raza):
#         self.raza = raza
    
#     #functia care converteste de la obiect la str
#     def __str__(self):
#         return f"Perimetru {self.perimetru} Aria {self.aria} Diametru {self.diametru}"
#         return 'Acesta este un string din harcodat din clasa Cerc , unde se va printa???'
        
#     def perimetru(self):
#         return self.raza * math.pi * 2
    
#     def aria(self):
#         return math.pi * self.raza**2
    
#     def diametru(self):
#         return self.raza*2
    
#     def arata_valorile(self):
#         print("Perimetrul este : ", self.perimetru())
#         print("Aria este : ",self.aria())
#         print('Diametrul este : ', self.diametru() )

# cerc1 = Cerc(1)
# cerc1.arata_valorile()

class Paralelipiped:
    def __init__(self,lungime,latime,unghi):
        self.lungime = lungime
        self.latime = latime
        self.unghi = unghi
    
    def forma(self):
        if self.lungime == self.latime and self.unghi == 90:
            return print("Este patrat")
        elif self.lungime != self.latime and self.unghi == 90:
            return print('Este dreptunghi')
        elif self.lungime != self.latime and self.unghi != 90 :
            return print("Este paralelipiped")
 
forma1=Paralelipiped(10,12,3)    
forma2=Paralelipiped(10,10,3)        
forma3=Paralelipiped(10,12,90)    
forma1.forma()
forma2.forma()
forma3.forma()