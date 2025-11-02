class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.mileage = 0
    def describe(self):
        print("This is a " + str(self.year) + " " + self.make + " " + self.model)
        print("Mileage: " + str(self.mileage) + " miles")

    def engine(self):
        print(self.model + " engine starts. Vroom!")
    
    def drive(self, miles):
        self.mileage = self.mileage + miles
        print(self.model + " was driven " + str(miles) + " miles.")

# inheritance of car -> Electic car
class ElectricCar(Car):
    def __init__(self, make, model, year):
        super().__init__(make, model, year) #to call parent (notice:"super().")
        self.battery_size = 85
    
    def engine(self):
        print(self.model + " motor is silent. Ready to drive.")

my_normal_car = Car("Honda", "Civic", 2022)
my_electric_car = ElectricCar("Tesla", "Model 3", 2024)

print("--- The Honda ---")
my_normal_car.describe()
my_normal_car.engine()

print("\n--- The Tesla ---")
my_electric_car.describe()# This method was INHERITED
my_electric_car.engine() # This method was OVERRIDDEN
