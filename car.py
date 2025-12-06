class Car:
    def __init__(self, car_id, brand, model, year, available=True):
        self.car_id = str(car_id)
        self.brand = brand
        self.model = model
        self.year = year
        self.available = bool(available)

    def display_info(self):
        status = "Available" if self.available else "Not Available"
        print(f"{self.car_id}: {self.brand} {self.model} ({self.year}) - {status}")


class Client:
    def __init__(self, name):
        self.name = name

    def view_available_cars(self, rental_system):
        print(f"\nДоступні авто для {self.name}:")
        rental_system.show_available_cars()

    def book_car(self, car_id, rental_system):
        rental_system.create_rental(self, str(car_id))
