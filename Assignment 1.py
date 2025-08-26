# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")
    
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")


# Derived class (inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu
    
    # Encapsulation example (private method with _)
    def _boost_mode(self):
        print("Boost mode activated for smooth gaming! ⚡")

    # Polymorphism (method overriding)
    def info(self):
        print(f"[Gaming Phone 🎮] Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, GPU: {self.gpu}")


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = GamingPhone("Asus", "ROG 7", 512, "Adreno 740")

# Using methods
phone1.info()
phone1.call("0742140658")

print()  # line break

phone2.info()
phone2.call("0712345678")
phone2._boost_mode()
