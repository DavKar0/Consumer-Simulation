import numpy as np

class consumer:
    def __init__(self, fortune, decay_amount, salary):
        self.fortune = fortune
        self.decay_amount = decay_amount
        self.salary = salary

    def consume(self, good, amount):
        self.fortune -= good.price * amount
        good.consume(amount)

    def decay(self):
        self.fortune -= self.decay_amount

    def receive_income(self):
        self.fortune += self.salary

    def set_salary(self, new_salary):
        self.salary = new_salary
    
    def set_decay(self, new_decay_amount):
        self.decay_amount = new_decay_amount

class good:
    def __init__(self, price, amount):
        self.price = price
        self.amount = amount

    def set_price(self, new_price):
        self.price = new_price

    def consume(self, amount):
        self.amount -= amount