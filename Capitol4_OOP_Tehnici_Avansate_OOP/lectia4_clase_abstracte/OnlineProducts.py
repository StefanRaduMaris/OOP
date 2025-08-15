

from abc import ABC, abstractmethod

class OnlineProducts(ABC):
    @abstractmethod
    def calculate_discount(self):
        pass

    @abstractmethod
    def display_details(self):
        pass