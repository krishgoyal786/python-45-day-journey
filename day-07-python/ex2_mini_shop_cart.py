from pathlib import Path

# Saves receipt.txt inside the same folder as this script
RECEIPT_FILE = Path(__file__).parent / "receipt.txt"


class Item:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self, number):
        print(f"{number}. {self.name} - Rs.{self.price} ({self.stock} left)")

    def buy(self, qty):
        if qty <= 0:
            print("Quantity must be 1 or more.")
            return False
        if qty > self.stock:
            print(f"Sorry, only {self.stock} left in stock.")
            return False

        self.stock = self.stock - qty
        return True


shop = [
    Item("Keyboard", 799, 10),
    Item("Mouse", 499, 25),
    Item("USB Cable", 199, 15),
]
cart = []


def show_shop():
    print("\n--- SHOP ITEMS ---")
    number = 1
    for item in shop:
        item.show_info(number)
        number = number + 1


def buy_item():
    show_shop()
    try:
        pick = int(input("Enter item number: "))
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Please enter numbers only.")
        return

    if pick < 1 or pick > len(shop):
        print("Invalid item number.")
        return

    chosen = shop[pick - 1]
    if chosen.buy(qty):
        cost = chosen.price * qty
        cart.append({"name": chosen.name, "qty": qty, "cost": cost})
        print(f"Added {qty} x {chosen.name} to cart!")


def view_cart():
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    print("\n--- YOUR CART ---")
    total = 0
    for cart_item in cart:
        print(f"{cart_item['name']} x {cart_item['qty']} = Rs.{cart_item['cost']}")
        total = total + cart_item["cost"]
    print(f"Total Bill: Rs.{total}")


def checkout():
    if len(cart) == 0:
        print("Your cart is empty.")
        return

    total = 0
    with open(RECEIPT_FILE, "a") as file:
        file.write("=== RECEIPT ===\n")
        for cart_item in cart:
            file.write(f"{cart_item['name']} x {cart_item['qty']} = Rs.{cart_item['cost']}\n")
            total = total + cart_item["cost"]
        file.write(f"Total Bill: Rs.{total}\n")
        file.write("---------------\n")

    print(f"Checkout complete! Total paid: Rs.{total}")
    print("Receipt saved to receipt.txt.")
    cart.clear()


while True:
    print("\n=== MINI SHOP ===")
    print("1. View Shop")
    print("2. Buy Item")
    print("3. View Cart & Total")
    print("4. Checkout (Save Receipt)")
    print("5. Exit")

    choice = input("Choose (1-5): ")

    if choice == "1":
        show_shop()
    elif choice == "2":
        buy_item()
    elif choice == "3":
        view_cart()
    elif choice == "4":
        checkout()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
