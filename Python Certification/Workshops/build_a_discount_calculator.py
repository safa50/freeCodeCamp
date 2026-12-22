from abc import ABC, abstractmethod

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f'{self.name} - ${self.price:.2f}'

class DiscountStrategy(ABC):
    @abstractmethod
    def is_applicable(self, product, user_tier):
        pass

    @abstractmethod
    def apply_discount(self, product):
        pass

product = Product('Wireless Mouse', 50)
print(product)

try:
    DiscountStrategy()
except TypeError as e:
    print(e)