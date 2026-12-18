# Day 6: Error Handling (`try / except`), Modules (`import`), & Files

Until today:
- If a user typed `"hello"` when your program expected a number, the program **crashed**.
- When your program closed, all data in lists/dictionaries **disappeared**.

Today you'll solve both problems!

---

## Concept 1: `try / except` (Stop Crashes Gracefully)

When code might fail (like converting user input to `int`), put it inside `try:`:

```python
try:
    age = int(input("Enter your age: "))
    print(f"Your age is {age}")
except ValueError:
    print("Please enter numbers only!")
```
- If the user types `21` → `try` runs normally and `except` is skipped.
- If the user types `abc` → instead of crashing, Python jumps straight to `except ValueError:`.

---

## Concept 2: Modules (`import`)

Python comes with built-in toolkits called **modules**. You bring them in with `import`:

```python
import random

secret = random.randint(1, 10)  # random number between 1 and 10
print("Random number:", secret)
```

---

## Concept 3: Saving & Reading Files (`with open(...)`)

To save data permanently on your hard drive, use `with open(filename, mode) as file:`:
- `"w"` = **write** (creates file or overwrites old content)
- `"a"` = **append** (adds new lines to the end without deleting old ones)
- `"r"` = **read** (reads the file)

```python
# Save a line to a file
with open("notes.txt", "a") as file:
    file.write("Learn Django\n")

# Read the whole file
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)
```
*(Notice `\n` adds a new line at the end, and `with` automatically closes the file safely when done!)*

---

## Today's 3 Exercises (Inside `day-06-python`)

1. **`ex1_safe_number.py`**
   - Use `while True:` + `try / except ValueError:` to ask the user for a valid integer until they actually type a number.
   - Once valid, print `You entered: <num>` and `break`.

2. **`ex2_guess_game.py`** *(Mini Game!)*
   - Use `import random` to pick a secret number from `1` to `20`.
   - Let the user guess in a `while True:` loop, using `try / except ValueError:` so bad input doesn't crash the game.
   - Give hints: `"Too low!"`, `"Too high!"`, or `"Correct in <attempts> tries!"` (and `break`).

3. **`ex3_notes_saver.py`** *(Persistent Notes App)*
   - Show a menu: `1. Add note`, `2. View notes`, `3. Exit`.
   - Option `1` appends the note (plus `\n`) to `day-06-python/notes.txt`.
   - Option `2` reads and prints `day-06-python/notes.txt` (handle `FileNotFoundError` cleanly if no notes exist yet!).

4. **`ex4_daily_expense_log.py`** *(All Day 6 Concepts Combined!)*
   - Import `date` from `datetime` to automatically record today's date.
   - Use `try / except ValueError` so invalid expense amounts don't crash the program.
   - Save each expense as `date,item,amount` inside `expenses.txt`, and when viewing, read all lines with `.readlines()`, split by `","`, and calculate the **Total Spent**!

---

### How to Run Your Day 6 Files
```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" day-06-python\ex1_safe_number.py
```
