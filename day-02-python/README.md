# Day 2: `f-strings` & Making Decisions (`if / elif / else`)

Today you will learn how programs **make decisions** (like checking if a password is correct or if a student passed).

---

## Concept 1: `f-strings` (Clean Text Formatting)

Yesterday, `print("Hello", name, ", welcome!")` added an unwanted space before the comma.
With an **f-string** (put `f` right before the opening quote), you can place variables directly inside `{ }`:

```python
name = "Krish"
age = 21

print(f"Hello {name}, next year you will be {age + 1} years old.")
```
Output: `Hello Krish, next year you will be 22 years old.`

---

## Concept 2: Comparisons (`==`, `!=`, `>`, `<`, `>=`, `<=`)

A comparison produces either **`True`** or **`False`**:
- `==` : equal to *(careful: `=` stores a value, `==` compares two values!)*
- `!=` : not equal to
- `>` / `<` : greater than / less than
- `>=` / `<=` : greater than or equal / less than or equal

---

## Concept 3: `if`, `elif`, `else` and Indentation

Python uses **indentation** (4 spaces, or 1 `Tab` in VS Code) to know which lines belong inside an `if`:

```python
age = int(input("Enter your age: "))

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
```

When there are **more than two choices**, use `elif` ("else if"):

```python
temp = int(input("Temperature: "))

if temp >= 35:
    print("Very hot")
elif temp >= 20:
    print("Pleasant")
else:
    print("Cold")
```

---

## Concept 4: Combining Conditions (`and`, `or`)

- `and`: **both** conditions must be `True`.
- `or`: **at least one** condition must be `True`.

```python
username = input("Username: ")
password = input("Password: ")

if username == "admin" and password == "1234":
    print("Login successful!")
else:
    print("Wrong username or password.")
```

---

## Today's 3 Exercises (Inside `day-02-python`)

1. **`ex1_voting_check.py`**
   - Ask for `name` and `age` (`int(input(...))`).
   - If `age >= 18`, print using an f-string: `Hi <name>, you can vote.`
   - Otherwise, print: `Hi <name>, you need to wait <18 - age> more years.`

2. **`ex2_grade_checker.py`**
   - Ask for `marks` (`int(input("Enter marks (0-100): "))`).
   - Print the grade:
     - `90` or above → `Grade A`
     - `75` to `89` → `Grade B`
     - `50` to `74` → `Grade C`
     - Below `50` → `Fail`

3. **`ex3_simple_login.py`**
   - Ask for `username` and `password`.
   - Check if `username == "krish"` **and** `password == "python123"`.
   - Print `"Welcome back!"` if both match, otherwise `"Access denied."`.

---

### How to Run Your Day 2 Files
In VS Code: open the file, save (**Ctrl + S**), and click **▶** (or run in terminal):
```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" day-02-python\ex1_voting_check.py
```
