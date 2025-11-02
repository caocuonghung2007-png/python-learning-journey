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

my_car = Car("Toyota", "Camry", 2025) 

print("--- My Car's Info ---")
my_car.describe() 

print("--- Driving the car ---")
my_car.drive(150) 
my_car.drive(50)  

print("--- Final Info ---")
my_car.describe() 