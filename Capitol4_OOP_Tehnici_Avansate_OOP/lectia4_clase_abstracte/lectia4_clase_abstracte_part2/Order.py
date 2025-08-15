

from abc import ABC , abstractmethod

#calculate_total şi send_confirmation

class Order(ABC):

    @abstractmethod
    def calcualate_total(self):
        pass

    @abstractmethod
    def send_confirmation(self):
        pass