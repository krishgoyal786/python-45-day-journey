# Day 4: Lists & Dictionaries (Storing Multiple Items)

So far, each variable held **one** value (`name = "Krish"`).  
Today you'll learn how to store **collections of data**—this is one of the most important concepts in web development (shopping carts, user lists, database rows, and JSON APIs all use lists and dictionaries!).

---

## Concept 1: Lists (`[ ]`) — Ordered Items

A **list** holds multiple items inside square brackets `[ ]`:

```python
skills = ["Python", "HTML", "CSS"]

print(skills[0])    # Python  (counting starts at 0!)
print(skills[1])    # HTML
print(len(skills))  # 3       (total number of items)
```

### Changing a List & Looping Through It
```python
skills = ["Python", "HTML"]
skills.append("Django")     # adds to the end
skills.remove("HTML")       # removes "HTML"

for skill in skills:
    print("Skill:", skill)
```

---

## Concept 2: Dictionaries (`{ }`) — `key: value` Pairs

A **dictionary** stores data with **labels** (called keys) inside curly braces `{ }`:

```python
student = {
    "name": "Krish",
    "branch": "BTech CSE",
    "semester": 8
}

print(student["name"])          # Krish
student["college"] = "ABC Univ" # add a new key
student["semester"] = 8         # update an existing key
```

### Looping Through a Dictionary
```python
for key, value in student.items():
    print(f"{key} -> {value}")
```

### List vs Dictionary (When to Use Which?)
- **List `[ ]`**: A sequence of similar items (e.g., list of tasks, list of prices).
- **Dictionary `{ }`**: One thing with named properties (e.g., one user's `name`, `email`, `age`).

---

## Today's 3 Exercises (Inside `day-04-python`)

1. **`ex1_skill_list.py`**
   - Start with `skills = ["Python", "HTML", "CSS"]`.
   - Ask the user for one new skill (`input(...)`) and add it using `.append(...)`.
   - Print how many skills are in the list using `len(skills)`.
   - Use a `for` loop to print each skill.

2. **`ex2_profile_dict.py`**
   - Create a dictionary `profile` with `"name"`, `"branch"`, and `"goal"`.
   - Ask the user for their `"city"` and add `profile["city"] = ...` to the dictionary.
   - Loop through `profile.items()` and print every `key: value` cleanly with an f-string.

3. **`ex3_todo_app.py`** *(Mini Project combining Days 2, 3, and 4!)*
   - Create an empty list `tasks = []`.
   - Use a `while True:` loop that shows a menu:
     - `1. Add task`
     - `2. View tasks`
     - `3. Remove task`
     - `4. Exit`
   - Let the user pick `1`, `2`, `3`, or `4` and perform that action! *(Check `if task in tasks:` before calling `tasks.remove(task)` so it doesn't crash if the task isn't found.)*

---

### How to Run Your Day 4 Files
```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe" day-04-python\ex1_skill_list.py
```
