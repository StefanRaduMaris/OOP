

from OnlineOrder import *
from InStoreOrder import *

laptop = OnlineOrder('Asus',1200)
phone = InStoreOrder('Samsung',4000)


print(laptop.send_confirmation())

print(phone.send_confirmation())