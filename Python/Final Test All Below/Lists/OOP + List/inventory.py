class Product:
    def __init__(self, name):
        self.stats = {}
        self.stats["name"] = name
    
    def set_stat(self, key, value):
        self.stats[key] = value

    def show_stats(self):
        print(self.stats)

item1 = Product("Laptop")
item1.set_stat("price", 1000)
item1.set_stat("color", "silver")
item1.set_stat("stock", 20)

item2 = Product("Mouse")
item2.set_stat("price", 50)
item2.set_stat("wireless", True)

item1.show_stats()
item2.show_stats()