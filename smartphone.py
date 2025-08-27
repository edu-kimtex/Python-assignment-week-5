# Parent class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"📞 Calling {number} from {self.brand} {self.model}...")
    
    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB")


# Child class (Inheritance + Polymorphism Example)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  # Inherit attributes from Smartphone
        self.gpu = gpu
    
    def info(self):  # Polymorphism: Overriding method
        print(f"🎮 Gaming Phone: {self.brand} {self.model}, Storage: {self.storage}GB, GPU: {self.gpu}")
    
    def play_game(self, game):
        print(f"Launching {game} on {self.brand} {self.model} with {self.gpu} GPU ⚡")


# Example usage
phone1 = Smartphone("Samsung", "S23", 256)
phone1.info()
phone1.call("+254712345678")

gaming_phone = GamingPhone("Asus", "ROG Phone 7", 512, "Adreno 740")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
