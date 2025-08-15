

travel_pass = 3

class STBCard():
    def __init__(self,name ='Nenominal',travel = 0,credit = 0):
        self.__name = name
        self.travel = travel
        self.credit = credit
    
    def __str__(self):
        return f'Nume {self.name} Number of travels : {self.travel} Your credit : {self.credit}'
    
    def display_info(self):
        print(self.__str__())

    def validate_travel(self):
        global travel_pass
        if self.travel != 0 : 
            self.travel -= 1
            return print(f'You can travel.You still have {self.travel}')
        elif self.credit >= travel_pass :
            self.credit -= travel_pass
            return print(f'You can travel.You still have {self.travel}')
        else:
            return print('You cant travel,please recharge')

    def check_credit(self):
        if self.credit >= 0:
            return f'Your credit is valide and the you have {self.credit}'
  
        
    def check_travel(self):
        if self.travel >= 0 :
            return f'You still have {self.travel} travels '
    
    def recharge_credit(self,money):
        if money > 0:
            self.credit += money 
        return print(f'This is your credit : {self.credit}')

    def recharge_travel(self,money):
        result_travel = 0
        result_credit = 0 
        global travel_pass
        if money > 0 :
            result_travel = int(money / travel_pass)
            result_credit = money % travel_pass 
            self.travel += result_travel
            self.credit += result_credit
        return print(  f' Number of travels : {self.travel}  Number of credit remain : {self.credit}')

p = STBCard('Alin',2,15)
p1 = STBCard("", 100, 100)
p2 = STBCard('Maria', 0, 0)



p.validate_travel()
p.display_info()
p1.validate_travel()
p2.validate_travel()


