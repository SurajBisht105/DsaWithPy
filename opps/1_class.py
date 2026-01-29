class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def full_name(self):
        return f"{self.brand} {self.model}"


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

my_car = Car("Toyota","Corolla")
my_Electric_car =ElectricCar("Tesla", "Model S", "85 KWH")

print(my_car.model)
print(my_car.brand)
print(my_car.full_name())

print(my_Electric_car.brand)
print(my_Electric_car.model)
print(my_Electric_car.full_name())
