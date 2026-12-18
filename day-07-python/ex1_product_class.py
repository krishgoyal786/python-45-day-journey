class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        print(f"{self.name} - Rs.{self.price} ({self.stock} in stock)")

    def restock(self, amount):
        if amount <= 0:
            print("Restock amount must be greater than 0.")
            return
        self.stock += amount
        print(f"Restocked {self.name} by {amount}. New stock: {self.stock}")


inventory = [
    Product("Keyboard", 799, 10),
    Product("Mouse", 499, 25),
    Product("USB Cable", 199, 5),
]

print("--- Initial Inventory ---")
for item in inventory:
    item.show_info()

print("\n--- Restocking USB Cable ---")
inventory[2].restock(10)

print("\n--- Updated Inventory ---")
for item in inventory:
    item.show_info()
