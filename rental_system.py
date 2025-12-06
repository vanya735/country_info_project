import pandas as pd
from car import Car
from playlist_service import PlaylistService

class Rental:
    def __init__(self, rental_id, client, car, playlist_name=None, playlist_link=None):
        self.rental_id = rental_id
        self.client = client
        self.car = car
        self.playlist_name = playlist_name
        self.playlist_link = playlist_link

    def generate_confirmation(self):
        print("\n=== Підтвердження Прокату ===")
        print(f"Номер оренди: {self.rental_id}")
        print(f"Клієнт: {self.client.name}")
        print(f"Авто: {self.car.brand} {self.car.model}")
        if self.playlist_name:
            print(f"Опція: Ідеальний Плейлист ({self.playlist_name})")
            print(f"Посилання на плейлист: {self.playlist_link}")
        print("==============================\n")


class RentalSystem:
    def __init__(self, csv_file='cars.csv'):
        self.csv_file = csv_file
        self.cars = []
        self.rentals = []
        self.playlist_service = PlaylistService()
        self.load_cars_from_csv()

    def load_cars_from_csv(self):
        df = pd.read_csv(self.csv_file)
        for _, row in df.iterrows():
            available = row['available']
            if isinstance(available, str):
                available = available.strip().lower() == 'true'
            car = Car(
                car_id=row['car_id'],
                brand=row['brand'],
                model=row['model'],
                year=row['year'],
                available=available
            )
            self.cars.append(car)

    def save_cars_to_csv(self):
        data = []
        for car in self.cars:
            data.append({
                'car_id': car.car_id,
                'brand': car.brand,
                'model': car.model,
                'year': car.year,
                'available': car.available
            })
        df = pd.DataFrame(data)
        df.to_csv(self.csv_file, index=False)

    def show_available_cars(self):
        available_any = False
        for car in self.cars:
            if car.available:
                car.display_info()
                available_any = True
        if not available_any:
            print("Немає доступних авто.")

    def create_rental(self, client, car_id):
        for car in self.cars:
            if str(car.car_id) == str(car_id) and car.available:
                print(f"\nБронювання авто {car.brand} {car.model}...")
                car.available = False

                playlist_name = None
                playlist_link = None

                choice = input("Бажаєте додати опцію 'Ідеальний Плейлист'? (yes/no): ").strip().lower()
                if choice == "yes":
                    print("\nДоступні настрої/жанри:")
                    for name in self.playlist_service.playlists.keys():
                        print(" -", name)
                    user_choice = input("\nВведіть назву настрою/жанру точно так, як в списку: ").strip()
                    link = self.playlist_service.get_playlist(user_choice)
                    if link:
                        playlist_name = user_choice
                        playlist_link = link
                        print(f"Додано плейлист: {playlist_name}")
                    else:
                        print("Немає такого плейлиста. Опцію не додано.")

                rental = Rental(
                    rental_id=len(self.rentals) + 1,
                    client=client,
                    car=car,
                    playlist_name=playlist_name,
                    playlist_link=playlist_link
                )
                self.rentals.append(rental)
                rental.generate_confirmation()
                self.save_cars_to_csv()
                return

        print("❌ Авто недоступне або не знайдено.")
