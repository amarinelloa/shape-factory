class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        return f"Car: {self.color} {self.brand}"

class ElectricCar(Car):

    def describe(self):
        return f"Electric car: {self.color} {self.brand}"

    def charge(self):
        text = self.describe()
        return text + " charging"
        
    

my_car = Car("Fiat", "Red")
print(my_car.describe())
