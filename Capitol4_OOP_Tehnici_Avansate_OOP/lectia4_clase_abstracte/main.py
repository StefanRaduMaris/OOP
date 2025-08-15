


from DigitalProducts import *
from PhisicalyProducts import *
from SubscriptionProduct import *

ebook = DigitalProducts("E-book on Python", 20, 15)

laptop = PhysicalProducts("Gaming Laptop", 1500, 2.5)
ebook.display_details()

laptop.display_details()
print(f"Discount for {ebook.name}: ${ebook.calculate_discount()}")

print(f"Discount for {laptop.name}: ${laptop.calculate_discount()}")

antivirus = SubscriptionProduct('Avira',300,'12 months')
antivirus.display_details()
print(f'Discont for {antivirus.name}: ${antivirus.calculate_discount()}')
