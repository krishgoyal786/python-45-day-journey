# Day 1: Python From Scratch

Welcome to Day 1! Today's goal is simple: get Python running on your computer and write your first 3 small programs **by typing every line yourself**.

---

## Step 1: Good News — Python 3.13.4 Is Already Installed!

You do **not** need to download Python—**Python 3.13.4** is already installed on your system at:
`C:\Users\krish\AppData\Local\Programs\Python\Python313\python.exe`

Right now, typing `python` directly in PowerShell doesn't find it because that folder isn't listed in your `PATH` yet. You have two easy options:

- **Option 1 (Fastest in terminal):** Add it to your user `PATH` once by running this in PowerShell, then open a **new** terminal:
  ```powershell
  $py = "$env:LOCALAPPDATA\Programs\Python\Python313"
  $scripts = "$py\Scripts"
  $oldPath = [Environment]::GetEnvironmentVariable("Path", "User")
  [Environment]::SetEnvironmentVariable("Path", "$py;$scripts;$oldPath", "User")
  ```
  After opening a new terminal, test with:
  ```powershell
  python --version
  ```

- **Option 2 (Zero PATH setup):** Run files directly with:
  ```powershell
  & "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" ex1_intro.py
  ```
  *(Or open this folder in VS Code and click the **Run ▶** button on your `.py` file.)*

---

## Step 2: Today's 4 Core Concepts

### 1. `print()` — Showing output on the screen
```python
print("Hello, world!")
print(10 + 5)
```
- Text goes inside quotes (`"..."` or `'...'`).
- Numbers do **not** need quotes.

### 2. Variables — Storing data in a named box
```python
name = "Krish"
age = 21
height = 5.8

print(name)
print(age)
```
- `"Krish"` is a **string** (`str` — text).
- `21` is an **integer** (`int` — whole number).
- `5.8` is a **float** (`float` — decimal number).

### 3. `input()` — Taking input from the user
```python
name = input("What is your name? ")
print("Welcome,", name)
```
- `input(...)` **always** gives you text (`str`), even if the user types a number!

### 4. Converting text to numbers with `int()`
If you want to do math with what the user typed, convert it to an `int` (or `float`):
```python
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
print("Sum is:", num1 + num2)
```

---

## Step 3: Your 3 Exercises (Write These Yourself!)

Create these 3 files inside this `day-01-python` folder and run each one with `python filename.py`.

### Exercise 1: `ex1_intro.py`
Write a program that:
1. Stores your **name**, **branch** (e.g., `"BTech CSE"`), and **target days** (e.g., `45`) in 3 variables.
2. Prints a clean introduction sentence using those variables, such as:
   `Hi, I am Krish. I am in BTech CSE and I am starting my 45-day coding journey.`

### Exercise 2: `ex2_age_next_year.py`
Write a program that:
1. Asks the user for their **name** using `input()`.
2. Asks the user for their **current age** using `input()` and converts it with `int()`.
3. Prints: `Hello <name>, next year you will be <age + 1> years old.`

### Exercise 3: `ex3_simple_calc.py`
Write a program that:
1. Asks the user to enter **two numbers**.
2. Prints their **sum** (`+`), **difference** (`-`), and **product** (`*`) on separate lines with clear labels.

---

## How to Run Your Code
Inside the `day-01-python` folder in your terminal:
```powershell
python ex1_intro.py
```

When you finish writing them (or if you hit any error you don't understand), tell me and I'll check your code!
