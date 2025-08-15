

# l = [ 42 , 13 , 61 , 2 , -42, 868 , 1, -11 , -32, 300]
# #varianta 1
# contor_max=-100000
# contor_minim=1000000

# for i in l:
#     if i > contor_max :
#         contor_max = i
#     if i < contor_minim :
#         contor_minim =i 

# print("Cel mai mare numar este ", {contor_max})
# print("Cel mai mic numar este ",{contor_minim})

# #varianta 2

# contor_max2=max(l)
# contor_minim2=min(l)

# print(f"Cel mai mare numar este ", {contor_max2})
# print(f"Cel mai mic numar este ",{contor_minim2})

# # exercitii anagrame

def este_palindrom():

    s1 = input('Introduceti un cuvant ')
    if s1.isalpha() == True:
        for i in range(len(s1)):
            print(i)
            if s1[0+i] != s1[-1-i]:
                print(s1[0+i])
                print(s1[-1-i])
                rezultat = "Nu sunt palindroame"  
            else:
                rezultat = "Sunt palindroame"
    print(rezultat)
    return rezultat            
            


este_palindrom()