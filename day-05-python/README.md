# Day 5: Functions (`def`, Parameters, `return`)

As programs grow bigger, putting everything in one giant list of lines becomes messy.  
**Functions** let you package a piece of logic under a name so you can reuse it cleanly—in Django, almost every webpage you build is handled by a Python function (or class)!

---

## Concept 1: Defining & Calling a Function (`def`)

```python
def say_hello():
    print("Hello! Welcome to Python.")

# Calling the function:
say_hello()
say_hello()
```
- `def` means **"define a function"**.
- Defining a function does **not** run it immediately—it runs when you **call** `say_hello()`.

---

## Concept 2: Parameters (Inputs to a Function)

You can pass data *into* a function using parentheses `( )`:

```python
def greet(name, role):
    print(f"Hi {name}, your goal is {role}!")

greet("Krish", "Web Developer")
greet("Aman", "Data Analyst")
```

---

## Concept 3: `return` vs `print()` *(Very Important!)*

- **`print()`** only shows text on the screen. You **cannot** reuse that value in another calculation.
- **`return`** sends a result **back** so you can store it in a variable and use it later.

```python
def add(a, b):
    return a + b

result = add(10, 5)
print("Result is:", result)
print("Double is:", result * 2)
```
*(In Django later, every view function ends with `return ...` to send a webpage back to the browser!)*

---

## Today's 3 Exercises (Inside `day-05-python`)

1. **`ex1_greet_function.py`**
   - Create a function `introduce(name, branch)` that prints a clean introduction using an f-string.
   - Call it twice with two different names/branches.

2. **`ex2_calc_functions.py`**
   - Write 4 functions that **use `return`**: `add(a, b)`, `subtract(a, b)`, `multiply(a, b)`, and `divide(a, b)` (if `b == 0`, return `"Cannot divide by zero"`).
   - Ask the user for two numbers (`float`) and an operation (`+`, `-`, `*`, `/`), call the matching function, and print the returned result.

3. **`ex3_contact_book.py`**
   - Create an empty dictionary `contacts = {}`.
   - Write 3 helper functions:
     - `add_contact(contacts)` — asks for name & phone, saves `contacts[name] = phone`
     - `search_contact(contacts)` — asks for name, prints phone if found (or `"Not found"`)
     - `show_contacts(contacts)` — prints all saved contacts
   - Use a `while True:` menu (`1. Add`, `2. Search`, `3. View All`, `4. Exit`) that calls those functions.

---

### How to Run Your Day 5 Files
```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" day-05-python\ex1_greet_function.py
```
