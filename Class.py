class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.__brand = brand        # Encapsulation (private attribute)
        self.__model = model
        self.__storage = storage
        self.__battery = battery

    # Getter methods
    def get_brand(self):
        return self.__brand

    def get_model(self):
        return self.__model

    # Setter method for storage
    def set_storage(self, storage):
        self.__storage = storage

    # Method to display details
    def get_details(self):
        return f"{self.__brand} {self.__model} - Storage: {self.__storage}GB, Battery: {self.__battery}mAh"

    # Behavior methods
    def make_call(self, number):
        print(f"Calling {number} from {self.__brand} {self.__model}...")

    def take_photo(self):
        print(f"Photo taken with {self.__brand} {self.__model}'s camera!")

    # Method to charge the battery
    def charge_battery(self, amount):
        self.__battery += amount
        print(f"Battery charged to {self.__battery}mAh")

class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)  # Call parent constructor
        self.cooling_system = cooling_system

    # Override method (Polymorphism)
    def get_details(self):
        return super().get_details() + f", Cooling: {self.cooling_system}"

    def start_game_mode(self):
        print(f"Game Mode Activated on {self.get_brand()} {self.get_model()}!")

# Create a regular smartphone
phone1 = Smartphone("Samsung", "S25", 256, 4500)
print(phone1.get_details())
phone1.make_call("0703622678")
phone1.take_photo()

# Create a gaming smartphone
gaming_phone = GamingPhone("Asus", "ROG 7", 512, 6000, "Liquid Cooling")
print(gaming_phone.get_details())
gaming_phone.start_game_mode()

