

from OnlineProducts import *

class SubscriptionProduct(OnlineProducts):
    def __init__(self,name,price,subscription_valability):
        self.name = name
        self.price = price
        self.subscription_valability = subscription_valability
    
    def calculate_discount(self):
        return self.price * 0.15  # 15% reducere la abonament

    def display_details(self):
        print(f"Subscription Product: {self.name}"
              f'Price: ${self.price},'
              f'Valability: {self.subscription_valability}')
