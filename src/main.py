from car_rental import Car, Client, RentalSystem

system = RentalSystem()

system.add_car(Car(1, "Toyota", "Corolla", 2020))
system.add_car(Car(2, "BMW", "X5", 2022))
system.add_car(Car(3, "Honda", "Civic", 2019))

client = Client("Андрій")

client.view_available_cars(system)
client.book_car(2, system)
client.view_available_cars(system)
