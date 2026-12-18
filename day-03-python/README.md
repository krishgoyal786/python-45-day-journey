# Day 3: Loops (`for` and `while`)

Yesterday you taught Python how to make **decisions** (`if / else`).
Today you will teach Python how to **repeat work automatically** using loops!

---

## Concept 1: `for` Loops with `range()`

When you know **how many times** to repeat, use a `for` loop:

```python
for i in range(1, 6):
    print(i)
```
Output:
```text
1
2
3
4
5
```
- **Important rule:** `range(1, 6)` starts at `1` and stops **before** `6` (so it gives `1, 2, 3, 4, 5`).
- `range(5)` (with one number) gives `0, 1, 2, 3, 4` (5 items starting from `0`).

### Keeping a Running Total
```python
total = 0
for i in range(1, 5):
    total = total + i

print("Total:", total)   # 1 + 2 + 3 + 4 = 10
```

---

## Concept 2: `while` Loops

When you want to repeat **until a condition becomes `False`**, use a `while` loop:

```python
count = 1
while count <= 3:
    print("Attempt", count)
    count = count + 1
```
- Make sure something inside the loop changes `count`—otherwise it becomes an **infinite loop** (never stops!).
- *(If you ever accidentally create an infinite loop, click in the terminal and press **Ctrl + C** to stop it.)*

---

## Concept 3: `break` (Stop Early)

`break` exits a loop immediately:

```python
while True:
    word = input("Type 'exit' to stop: ")
    if word == "exit":
        print("Goodbye!")
        break
    print("You typed:", word)
```

---

## Today's 3 Exercises (Inside `day-03-python`)

1. **`ex1_table.py`** (Easy)
   - Ask the user for a number `n` (`int(input("Enter a number: "))`).
   - Use `for i in range(1, 11):` to print its multiplication table from `1` to `10`, e.g.:
     `5 x 1 = 5`
     `5 x 2 = 10` ...

2. **`ex2_sum.py`** (Medium)
   - Ask the user for a number `n`.
   - Use a `for` loop with `total = 0` to add all numbers from `1` to `n`.
   - Print `Sum from 1 to <n> is <total>`.

3. **`ex3_password_tries.py`** (Real-world mini project)
   - Give the user **3 attempts** to enter the password `"python123"`.
   - If they type the right password, print `"Access granted!"` and `break` out of the loop.
   - If they get it wrong, print `"Wrong password, try again."`.
   - *(Bonus: if all 3 attempts fail, print `"Account locked."`)*

---

### How to Run Your Day 3 Files
```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" day-03-python\ex1_table.py
```
