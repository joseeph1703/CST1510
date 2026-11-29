class Car:
    def __init__(self, id_plate, owner, brand, model, color, year, mileage=0):
        self.id_plate = id_plate
        self.owner = owner
        self.brand = brand
        self.model = model
        self.color = color
        self.year = year
        self.mileage = mileage

    def display_info(self):

        print(f"Car Info:")
        print(f"  Plate: {self.id_plate}")
        print(f"  Owner: {self.owner}")
        print(f"  Brand: {self.brand}")
        print(f"  Model: {self.model}")
        print(f"  Color: {self.color}")
        print(f"  Year: {self.year}")
        print(f"  Mileage: {self.mileage} km")

    def age(self):
        current_year = 2026
        return current_year - self.year

    def repaint(self, new_color):
        self.color = new_color
        print(f"The car has been repainted to {new_color}.")

    def drive(self, km):
        self.mileage += km
        print(f"The car has driven {km} km. Total mileage: {self.mileage} km.")

car1 = Car("AB-123-DXB", "Joseph", "Mercedes", "AMG GLE 63", "black", 2024, 800)

car1.display_info()
print("Car age:", car1.age(), "years")

car1.drive(120)
car1.repaint("Black")
car1.display_info()
