

# lista = [10, 2, 30, 50, 300, 10] 

# def media(ourlist):
#     suma = 0
#     for i in ourlist:
#         suma += i
#         media = suma / len(ourlist)
#     print(media)

# def media2(ourlist):
#     print(sum(ourlist)/len(ourlist))

# # media(lista)
# # media2(lista)

# lista_string =['diahUFjfsnjlf','asjf','asfhqbfjb','udfhh','bfiqbfiqbfifb','adhda','pefm']

# def lungime_string(ourlist):
#     lista2 = []
#     for i in ourlist:
#         if len(i) >= 5 :
#             lista2.append(i)
#     print(lista2)


input_string = "Salutare, ce mai faci?"

def eliminate_vocals(ourstr):
    vocale = "aeiouAEIOU" 
    sir2=''    
    for i in ourstr:
        if not i in vocale:
            sir2 += i      
    print(sir2)

# #eliminate_vocals(input_string)

# #al doilea cel mai mic numar
# numere = [10, 2, 30, 50, 300, 10] 

# def aldoileamin(ourlist):
#     minim = min(ourlist)
#     ourlist2=[]
#     for i in ourlist:
#         if not i == minim:
#             ourlist2.append(i)
#     minim2 = min(ourlist2)
#     print(minim2)

# #aldoileamin(numere)  

# persoane = {'Andreea' : 100000, 'Bob' : 4900, 
# 'Cosmin' : 12000, 'Darius' : 3000, 'Ema' : 9000}  

# def salariimari(ourdict):
#     lista_salarii_mari=[]
#     # for nume,salarii in ourdict.items():
#     #     print(nume,salarii)
#     #     if salarii > 4000:
#     #         lista_salarii_mari.append(salarii)
#     lista_salarii_mari.append([salarii for nume,salarii in ourdict.items() if salarii > 4000])
#     print(lista_salarii_mari)
    
# #salariimari(persoane)

# winners = [ 'Messi', 'Modric', 'Ronaldo', 'Ronaldo', 'Messi', 
# 'Ronaldo', 'Ronaldo', 'Messi','Messi' ,'Messi','Messi', 'Ronaldo',  
# 'Messi','Kaka']


# def createdict(ourlist):
#     dictionar ={}
#     ourlist2 = set(ourlist)
#     for i in ourlist2:
#         if i in ourlist:
#             dictionar[i]= ourlist.count(i)
#     print(dictionar)
# #createdict(winners)

# numere = [10, 2, 30, 50, 300, 10, 35,35]

# def instructiuni(ourlist):
#      print(max(ourlist))
#      print(sum(ourlist))
#      print(sorted(ourlist))
#      print(set(ourlist))
#      ourlist2 = list(reversed(ourlist))
#      print(ourlist2)
# #instructiuni(numere)

# # my_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# # my_new_list = []
# # for i in my_list:
# #     for j in i:
# #         my_new_list.append(j)
# # print(my_new_list)

# #my_list = print([str(i) for i in range(1,5) ])

# #matrice = [(i,j) for i in range(3) for j in range(3)]
# #print('\n'.join(' '.join(str((i, j)) for j in range(3)) for i in range(3)))
# #[print(*(f'({i}, {j})' for j in range(3))) for i in range(3)]

# # cursuri = (('Blockchain', ('MySQL', 310)), ('HTML', ('Python', 10))) 
# # for k,v in cursuri:
# #     for n in v:
# #         print(n)

# cursuri = ('python', 'blockchain', 'sql','sqk', 'testare') 
# # cursuri1 = print(sorted(cursuri))
# # cursuri2 = list(cursuri)
# # cursuri2.sort()
# # print(cursuri2)
# # cursuri3=list(cursuri)
# # for i in range(len(cursuri3)-1):
# #     for j in range(len(cursuri3)-1-i):
# #         if cursuri3[i] < cursuri3[j]:
# #             a = cursuri3[j]
# #             cursuri3[j] = cursuri3[i]
# #             cursuri3[i] = a
# # print(cursuri3)

# curs = ('python', 'blockchain', 'sql','sqk', 'testare') 
# cursuri = list(cursuri)
# for i in range(len(cursuri)):
#     for j in range(len(cursuri)):
#         if len(cursuri[i]) < len(cursuri[j]):
#             aux = cursuri[i]
#             cursuri[i] = cursuri[j]
#             cursuri[j] = aux
# #print(cursuri)

# curs = list(curs)
# for i in range(len(curs)):
#     cursuri = sorted(curs,key=len)
# #print(cursuri)

# curs.sort(key = len)
# #print(curs)

# cursanti = (('Monica', 29), ('Andrei', 21), ('Ion', 28))
# cursanti = sorted(cursanti ,key= lambda x : x[1])
# #print(cursanti)

# def suma_unice(our_list):
#     suma = 0
#     for i in our_list:
#         if our_list.count(i) == 1:
#             suma = suma + i
#     print(suma)

# lista1 = [1,2,2,3]
# lista = [1,1,1,1]
# lista2 = [1,2,3,4,5]

# # suma_unice(lista1)
# # suma_unice(lista)
# # suma_unice(lista2)



# numar = 0
# numar_roman="MDXVIII"
# for i in numar_roman:
#     if i == 'M':
#         numar += 1000
#     elif i == 'D':
#         numar += 500
#     elif i == 'C':
#         numar += 100
#     elif i == 'L':
#         numar += 50
#     elif i == 'X':
#         numar += 10
#     elif i == 'V':
#         numar += 5
#     elif i == 'I':
#         numar += 1
#print(numar)

# disctionara = [
#     ('M' , 1000),
#     ('CM' , 900),
#     ('D' , 500),
#     ('CD' , 400),
#     ('C' , 100),
#     ('XC' , 90),
#     ('L' , 50),
#     ('XL' , 40),
#     ('X' , 10),
#     ('IX' , 9),
#     ('V' , 5),
#     ('IV', 4),
#     ('I' , 1)
# ]
# numarul = 3584
# rezultat = ''
# for simbol,valoare in disctionara :
#     while numarul >= valoare :
#         numarul = numarul-valoare
#         rezultat += simbol
# print(rezultat)