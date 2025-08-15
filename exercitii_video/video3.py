

# # class Account():

# #     def __init__(self,money):
# #         self.money = money
    
# #     def __str__(self):
# #         return f'Suma din cont este {self.money}'

# #     def widthdraw(self,number):
# #         if self.money < number:
# #             return print(f'Insuficient founds')
# #         else : 
# #             self.money -= number
# #         return self.money
    
# #     def add_money(self,number):
# #         if number < 0 :
# #             return print(f'Imposible transaction')
# #         else:
# #             self.money += number
# #         return self.money 
    
# #     def showBalance(self):
# #         return print(self)

# # account1 = Account(300)
# # account1.widthdraw(301)
# # account2 = Account(400) 
# # account2.add_money(-3)
# # account1.showBalance()
# # account2.showBalance()

# class Calculator:
#     def __init__(self,number1,number2):
#         self.number1 = number1
#         self.number2 = number2
#     def __str__(self):
#         return f'Our variables are {self.number1},{self.number2}'
    
#     def sum(self):
#         return print(f'Sum equal : {self.number1 + self.number2}')
    
#     def dif(self):
#         return print(f'Dif equal : {self.number1 - self.number2}')   
    
#     def mul(self):
#         return print(f'Mul equal : {self.number1 * self.number2}')

#     def div(self):
#         if self.number2 != 0:
#             return print(f'Div equal {self.number1 / self.number2}')
#         else:
#             return print("Imposible to devide to 0")
        
# calcul = Calculator(343,92.2)
# print(calcul)
# calcul.sum()
# calcul.mul()
# calcul.div()
# calcul.dif()

class CalculatorBuzunar:
    def __init__(self):
        self.total = 0
    
    def __str__(self):
        return f"{self.total}"
    
    def add(self,valoare):
        self.total +=valoare
        print(self.total)
    
    def dif(self,valoare):
        self.total -=valoare
        print(self.total) 
    
    def mul(self,valoare):
        self.total *=valoare
        print(self.total)

    def div(self,valoare):
        self.total /=valoare
        print(self.total)

calc = CalculatorBuzunar()
print(calc)
calc.add(30)
calc.dif(32.9)
calc.mul(124)
calc.div(7)