# Our original class is the "Parent"
class Car:
    # (all our old code... __init__, describe, drive...)
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.mileage = 0
    
    def start_engine(self):
        print(self.model + " engine starts. Vroom!")

# ... (other methods)

# --- The NEW Child Class ---
# Notice we put (Car) in parentheses.
# This means "ElectricCar is a child of Car"
class ElectricCar(Car): 
    
    # 1. ADD a new __init__
    def __init__(self, make, model, year):
        # This is SUPER important. It calls the PARENT'S __init__ first.
        # This line sets up self.make, self.model, etc.
        super().__init__(make, model, year) 
        
        # Now we add a NEW attribute just for this class
        self.battery_size = 100 # (e.g., 100 kWh)

    # 2. OVERRIDE an old method
    # We redefine start_engine(). This one will be used instead.
    def start_engine(self):
        print(self.model + " is silent. Electric motor is ready.")

    # 3. ADD a new method
    def charge_battery(self):
        print("Charging the " + str(self.battery_size) + "kWh battery.")

# --- Main Program ---
my_tesla = ElectricCar("Tesla", "Model S", 2024)

# This method is INHERITED from the Car class!
my_tesla.drive(25) 
my_tesla.describe() 

# These methods are from the ElectricCar class!
my_tesla.start_engine() # This calls the OVERRIDDEN method
my_tesla.charge_battery() # This is the NEW method