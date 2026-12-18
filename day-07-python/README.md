# Day 7: OOP Basics (`class`, `object`, `__init__`) + Mini-Project

Until today, you stored data in separate variables, lists, and dictionaries, and wrote standalone functions to work on them.  
**Object-Oriented Programming (OOP)** lets you bundle **data + functions together** into one clean blueprint called a **`class`**.

> **Why this matters for Web Dev:** In Django, your database tables are Python classes (`class Product(models.Model):`), and many pages/APIs are classes too!

---

## Concept 1: `class` and `object` (Blueprint vs Real Thing)

Think of a **`class`** as a blueprint (e.g., the design for a Product), and an **`object`** as an actual item created from that blueprint (e.g., `"Keyboard"`, `"Mouse"`).

```python
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

# Creating objects (instances) from the Product class:
p1 = Product("Keyboard", 799, 10)
p2 = Product("Mouse", 499, 25)

print(p1.name, p1.price)   # Keyboard 799
print(p2.name, p2.stock)   # Mouse 25
```

### What are `__init__` and `self`?
- **`__init__`** is a special setup function (called a *constructor*) that runs **automatically** every time you create a new object like `Product("Keyboard", 799, 10)`.
- **`self`** means **"this specific object"**. When you write `p1 = Product(...)`, `self.name = name` attaches `name` specifically to `p1` (so `p1.name` doesn't mix up with `p2.name`).

---

## Concept 2: Methods (Functions Inside a Class)

A function written inside a `class` is called a **method**. Its first parameter is always `self` so it can read or update that object's own data.

```python
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        print(f"{self.name} — Rs.{self.price} ({self.stock} in stock)")

    def sell(self, qty):
        if qty <= self.stock:
            self.stock -= qty
            return True
        return False

item = Product("USB Cable", 199, 5)
item.show_info()   # USB Cable — Rs.199 (5 in stock)
item.sell(2)
item.show_info()   # USB Cable — Rs.199 (3 in stock)
```

---

## Today's Exercises (Inside `day-07-python`)

### 1. `ex1_product_class.py` *(Warm-Up)*
Practice creating and using a class before building the full shop:
- Create a `Product` class with `__init__(self, name, price, stock)`.
- Add two methods:
  - `show_info(self)` — prints name, price, and stock cleanly.
  - `restock(self, amount)` — adds `amount` to `self.stock` (ignore if `amount <= 0`).
- Create 3 product objects in a list `inventory = [...]`, loop through `inventory` to call `.show_info()` on each, restock one item, and print again.

---

### 2. `ex2_mini_shop_cart.py` *(Day 7 Mini-Project: Inventory & Mini Shop Cart CLI)*
Combine **OOP (`Item` class) + Lists/Dicts + `try/except` + File Saving**!

1. **`Item` class** (`name`, `price`, `stock`)
   - `show_info(self, number)` — displays the numbered product, price, and stock left.
   - `buy(self, qty)` — checks valid quantity and available stock, updates `self.stock`, and returns `True` or `False`.
2. **Lists & Helper Functions**
   - `shop` holds `Item` objects; `cart` stores purchased items as `{"name": ..., "qty": ..., "cost": ...}`.
   - `show_shop()`, `buy_item()`, `view_cart()`, and `checkout()` (saves the receipt to `day-07-python/receipt.txt` and clears `cart`).
3. **Main CLI Menu (`while True:`)**
   - `1. View Shop`, `2. Buy Item`, `3. View Cart & Total`, `4. Checkout (Save Receipt)`, `5. Exit`.

---

### How to Run Your Day 7 Files
```powershell
& "C:\Users\krish\AppData\Local\Programs\Python\Python313\python.exe" day-07-python\ex1_product_class.py
```
*(Or run `ex2_mini_shop_cart.py` the same way once you're ready!)*
