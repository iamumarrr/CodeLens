"""Local demonstration fixture, not the instructor-approved case study."""
class Engine:
    def start(self):
        return True

class Car:
    def __init__(self):
        self.engine = Engine()

class ElectricCar(Car):
    pass

def calculate(price, quantity):
    x = price * quantity
    return x + x * 0.10
