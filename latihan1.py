# SOAL 1

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Nama Restoran: {self.restaurant_name}")
        print(f"Jenis Masakan: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Restoran {self.restaurant_name} sekarang sudah BUKA!")

# Membuat instance (objek) bernama restaurant
restaurant = Restaurant("Blue Ocean Sushi", "Fusion Jepang")

# Mencetak kedua atribut secara terpisah
print(f"Akses Atribut 1: {restaurant.restaurant_name}")
print(f"Akses Atribut 2: {restaurant.cuisine_type}")

# Memanggil kedua metode
restaurant.describe_restaurant()
restaurant.open_restaurant()





#SOAL 2
# Membuat 3 restaurant yang berbeda
resto1 = Restaurant("Little Seoul", "Korea Selatan")
resto2 = Restaurant("Le Petit Bistro", "Prancis Modern")
resto3 = Restaurant("Bakso Solo", "Indonesia")

# Memanggil describe_restaurant() untuk setiap instance
print("--- Restoran 1 ---")
resto1.describe_restaurant()

print("\n--- Restoran 2 ---")
resto2.describe_restaurant()

print("\n--- Restoran 3 ---")
resto3.describe_restaurant()