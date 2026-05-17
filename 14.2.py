class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, location, working_hours):
        super().__init__(restaurant_name, cuisine_type)
        self.location = location
        self.working_hours = working_hours
        self.flavors = [] # сорта
        self.stick = [] # мороженое на палочке
        self.soft = [] # мягкое мороженое

        # 1. обычн сорта
    def add_flavor(self, flavor):
        self.flavors.append(flavor)

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)

    def has_flavor(self, flavor):
        return flavor in self.flavors

        #2. на палокче
    def add_stick(self, taste):
        self.stick.append(taste)

    def remove_stick(self, taste):
        if taste in self.stick:
            self.stick.remove(taste)

            # 3. мягкое
    def add_soft(self, taste):
        self.soft.append(taste)

    def remove_soft(self, taste):
        if taste in self.soft:
            self.soft.remove(taste)

    def show_all(self):
        print("Локация:", self.location)
        print("Время работы:", self.working_hours)
        print("Обычное мороженко:", self.flavors)
        print("На палочке:", self.stick)
        print("Мягкое:", self.soft)

cafe = IceCreamStand("холод", "кафе-мороженое", "пр Науки", "10:00-18:00")
cafe.add_flavor("фисташка")
cafe.add_flavor("банан")
cafe.add_stick("эскимо")
cafe.add_soft("пломбир мягкий")
cafe.show_all()

print("\nЕсть ли ваниль?", cafe.has_flavor("ваниль"))
cafe.remove_flavor("банан")
print("После удаления банана:", cafe.flavors)