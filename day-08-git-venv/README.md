# Day 8: Git, GitHub & Virtual Environments (`venv`, `pip`)

Today we go slow and cover **3 beginner skills** every web developer uses daily:
1. **Git (on your PC)** — taking clean snapshots ("commits") of your code.
2. **Virtual Environments (`.venv`) + `pip`** — keeping each Python project's installed libraries separate (required for Django!).
3. **GitHub (online)** — uploading your snapshots to your own portfolio repository.

---

## Part 1: Git Basics (4 Core Commands)

Think of saving a Git snapshot like taking a **photo**:
1. **`git init`** — Turns your current folder into a Git-tracked project (run only **once** per project).
2. **`git status`** — Shows which files are new, edited, or ready to save. *(Safe to run anytime!)*
3. **`git add .`** — Places your files onto the "photo stage" (ready to be included in the next snapshot).
4. **`git commit -m "message"`** — Actually takes the snapshot and attaches a short note describing what you built.

### First-Time Setup (Only Once on Your PC)
Git needs to know who took the snapshot:
```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

---

## Part 2: `.gitignore` & Virtual Environments (`.venv`, `pip`)

### Why `.venv`?
Later when you install **Django**, different projects might need different versions of packages.  
A **virtual environment (`.venv`)** creates a private Python box inside your project folder so packages stay organized.

```powershell
# Create a virtual environment named .venv
& "C:\Users\krish\AppData\Local\Programs\Python\Python313\python.exe" -m venv .venv

# Activate it in PowerShell
.\.venv\Scripts\Activate.ps1
```
Once active, you see `(.venv)` at the start of your terminal prompt, and you can install packages with `pip install <package>` (or `pip list` to see what's installed).

### Why `.gitignore`?
A `.gitignore` file tells Git **which folders/files NOT to upload to GitHub** (like `.venv/` or `__pycache__/`, which are huge or auto-generated).

---

## Part 3: GitHub (Saving Your Code Online)
1. Create a free account on GitHub (if you don't have one) and click **New Repository** (name it e.g. `python-45-day-journey`).
2. Connect your local folder and push:
```powershell
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```
