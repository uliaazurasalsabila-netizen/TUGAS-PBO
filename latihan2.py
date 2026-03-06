#SOAL 3

class User:
    def __init__(self, first_name, last_name, age, city):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.city = city

    def describe_user(self):
        print(f"Profil User: {self.first_name} {self.last_name}")
        print(f"Usia: {self.age} tahun")
        print(f"Kota: {self.city}")

    def greet_user(self):
        print(f"Halo {self.first_name}, selamat datang kembali!")

# Membuat beberapa instance user
user1 = User("lee", "Jong Suk", 26, "Jakarta")
user2 = User("Farras", "Fatih", 18, "Bangkinang")
user3 = User("Bae", "Suzy", 31, "Korea Selatan")

# Memanggil metode untuk setiap user
print("--- Data User 1 ---")
user1.describe_user()
user1.greet_user()

print("\n--- Data User 2 ---")
user2.describe_user()
user2.greet_user()

print("--- Data User 3 ---")
user3.describe_user()
user3.greet_user()
