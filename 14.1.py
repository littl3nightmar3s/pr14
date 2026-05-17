class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print("Название:", self.restaurant_name)
        print("Тип кухни:", self.cuisine_type)

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def show_flavors(self):
        print("Сорта мороженого:", ", ".join(self.flavors))

ice = IceCreamStand("холод", "кафе-мороженое", ["ваниль", "шоколад", "клубника"])
ice.show_flavors()
ice.describe_restaurant()