# 45-Day Web Development Roadmap (From Zero to Apply-Ready)

**Target Stack:** Python → Git/GitHub → HTML5 & CSS3 → JavaScript → SQL → Django + Django REST Framework  
**Target Roles:** Web Developer Intern, Trainee Software Engineer, Junior Python/Django Developer  
**Recommended Daily Effort:** 5–6 focused hours/day (see [daily-routine.md](./daily-routine.md))  
**Local Python Path:** `C:\Users\krish\AppData\Local\Programs\Python\Python313\python.exe` *(Git `2.55.0` is also installed)*  
**Resuming in a New Chat:** Open this `jan 2027` folder and say *"Check `roadmap/README.md` and continue from the next unchecked day."*

---

## Phase 1: Python Programming Foundations (Days 1–8)
*Goal: Build real coding logic so web frameworks make sense instead of feeling like magic.*

- [x] **Day 1 — Setup, `print()`, Variables, `input()`, `int()` / `float()`** *(Done in `day-01-python`)*
  - Built: Intro script, age next year, simple calculator, mini shop bill.
- [x] **Day 2 — `f-strings`, Comparisons (`==`, `>=`), `if / elif / else`, `and` / `or`** *(Done in `day-02-python`)*
  - Built: Voting check, grade checker, simple login check, even/odd checker.
- [x] **Day 3 — Loops (`for`, `while`, `range()`, `break`)** *(Done in `day-03-python`)*
  - Built: Multiplication table, sum 1 to N, 3-try password login, countdown.
- [x] **Day 4 — Lists & Dictionaries (Storing Multiple Items)** *(Done in `day-04-python`)*
  - Learn: `[ ]` lists (`append`, `remove`, looping a list) + `{ }` dictionaries (`key: value` pairs—just like JSON and database rows!).
  - Build: Grocery/To-Do list manager + Student marks dictionary lookup.
- [x] **Day 5 — Functions & Clean Code (`def`, parameters, `return`)** *(Done in `day-05-python`)*
  - Learn: Splitting code into reusable functions instead of repeating lines.
  - Build: Menu-driven Calculator & Contact Book using functions.
- [x] **Day 6 — Error Handling, Modules & Working with Files** *(Done in `day-06-python`)*
  - Learn: `try / except` (stopping crashes on bad input), `import` (`random`, `datetime`), reading/writing `.txt` / `.json` files.
  - Build: Number Guessing Game + Persistent Notes Saver (saves notes to a file!).
- [x] **Day 7 — Python Mini-Project + OOP Basics (`class`, `object`, `__init__`)** *(Done in `day-07-python`)*
  - Learn: Classes & objects (Django models and views use classes heavily).
  - Build: `Product` warm-up + **Inventory / Mini Shop Cart CLI** (saves receipts to `receipt.txt`).
- [x] **Day 8 — Git & GitHub + Virtual Environments (`venv`, `pip`)** *(Done in `day-08-git-venv`)*
  - Learn: `git init`, `git status`, `git add`, `git commit`, `git push`, `.gitignore`, and `python -m venv .venv`.
  - Output: Push your Days 1–7 work to your first real GitHub repository!

---

## Phase 2: Frontend Essentials (Days 9–17)
*Goal: Build clean, responsive web pages and make them interactive in the browser.*

- [x] **Day 9 — How the Web Works + HTML5 Basics** *(Done in `day-09-html`)*
  - Learn: Client vs Server, URLs, HTTP (`GET`/`POST`), HTML structure (`head`, `body`, headings, lists, links, images).
  - Build: Your first simple personal profile webpage (`index.html`).
- [x] **Day 10 — HTML Forms, Tables & Semantic Tags** *(Done in `day-10-html-forms-tables`)*
  - Learn: `<form>`, `<input>`, `<label>`, `<button>`, `<table>`, `<header>`, `<main>`, `<footer>` (Django relies heavily on HTML forms!).
  - Build: A Contact / Registration form page + Class Timetable table.
- [x] **Day 11 — CSS3 Basics (Colors, Fonts, Box Model)** *(Done in `day-11-css-basics`)*
  - Learn: Selectors, colors, margins, borders, padding, linking `style.css` to HTML.
  - Build: Style your profile page cleanly.
- [x] **Day 12 — CSS Flexbox & Responsive Design** *(Done in `day-12-css-flexbox-responsive`)*
  - Learn: `display: flex`, alignment, cards, navbars, media queries for mobile screens.
  - Build: A responsive **Portfolio Landing Page** (navbar + hero + 3 project cards).
- [x] **Day 13 — Bootstrap 5 (Fast, Clean UI for Backend Devs)** *(Done in `day-13-bootstrap`)*
  - Learn: Grid system, Bootstrap buttons, forms, cards, alerts, navbars.
  - Output: Rebuild a clean dashboard/form UI in half the time.
- [ ] **Day 14 — JavaScript Basics (Variables, Functions, Arrays, Objects)**
  - Learn: `let`, `const`, functions, arrays, objects (now easy because you already know Python!).
  - Build: Console-based JS practice scripts.
- [ ] **Day 15 — JavaScript DOM Manipulation & Events**
  - Learn: `document.querySelector`, `addEventListener`, changing page text/styles dynamically on button clicks.
  - Build: Interactive Counter + Show/Hide Password toggle + Live Form Validation.
- [ ] **Day 16 — Frontend Mini-Project**
  - Build: **Interactive To-Do List** or **Expense Calculator** in HTML + CSS + JS (add, delete, mark done).
- [ ] **Day 17 — Async JavaScript (`fetch()`) & JSON**
  - Learn: What JSON is and how browsers call backend APIs using `fetch()`.
  - Build: Simple Weather / Joke / Quote fetcher using a public free API.

---

## Phase 3: Databases & Django Core (Days 18–26)
*Goal: Connect Python to a real database and build dynamic full-stack web apps.*

- [ ] **Day 18 — SQL & Database Fundamentals**
  - Learn: Tables, rows, columns, Primary Key, Foreign Key, `SELECT`, `INSERT`, `UPDATE`, `DELETE`, `WHERE`, `JOIN`.
  - Practice: Run real SQL queries (SQLite / MySQL).
- [ ] **Day 19 — Django Setup & Architecture (MVT)**
  - Learn: `django-admin startproject`, `startapp`, `urls.py`, `views.py`, `HttpResponse`, how Model-View-Template works.
  - Build: Your first working Django server running locally!
- [ ] **Day 20 — Django Templates & Static Files**
  - Learn: Rendering HTML files, passing Python data to HTML (`{{ variable }}`, `{% for %}`, `{% if %}`), `base.html` template inheritance.
  - Build: Dynamic multi-page Django site.
- [ ] **Day 21 — Django Models, Migrations & Admin Panel**
  - Learn: Defining database tables in `models.py`, `makemigrations`, `migrate`, Django Admin superuser.
  - Build: Database-backed **Notes** or **Task** model manageable in Django Admin.
- [ ] **Day 22 — Django ORM (Reading & Filtering Data)**
  - Learn: `.objects.all()`, `.filter()`, `.get()`, `.order_by()`, `.count()`.
  - Build: Display real database items on your webpage with search/filter.
- [ ] **Day 23 — Django Forms & Create/Update (CRUD Part 1)**
  - Learn: `POST` requests, `{% csrf_token %}`, `ModelForm`, saving user-submitted data to the database.
  - Build: Working **Add** and **Edit** pages for your Notes/Tasks app.
- [ ] **Day 24 — Delete, Messages & URL Naming (CRUD Part 2)**
  - Learn: Delete confirmation, Django `messages` (success/error alerts), named URLs (`{% url '...' %}`).
  - Output: Complete CRUD **Notes / Task Manager App**!
- [ ] **Day 25 — User Authentication (Signup, Login, Logout)**
  - Learn: Django's built-in `User` model, `login_required`, password hashing, protecting routes.
  - Upgrade: Users can sign up and log in!
- [ ] **Day 26 — User-Owned Data & Relationships (`ForeignKey`)**
  - Learn: Linking records to the logged-in user (`user = models.ForeignKey(User, ...)`), ensuring users only edit/delete their own items.

---

## Phase 4: Flagship Project (Days 27–35)
*Goal: Build ONE impressive, real-world full-stack project cleanly from scratch.*

- [ ] **Day 27 — Plan & Setup Flagship Project**
  - Pick 1 project — **Recommended Idea:** *Step-by-Step Coding Tutor Web App* (pre-loaded daily lessons + progress tracking + context-aware AI Helper button!).
  - Design database models, pages, and clean GitHub repo.
- [ ] **Days 28–30 — Core Features (Auth + CRUD + Search/Filter)**
  - Build Signup/Login/Logout, Add/Edit/Delete records, search bar, status filters, and summary stats.
- [ ] **Days 31–32 — UI Polish & Validation**
  - Clean Bootstrap/CSS layout, mobile responsiveness, friendly error messages, empty states.
- [ ] **Days 33–34 — Testing, Edge Cases & `README.md`**
  - Fix bugs, test invalid inputs, write a clear `README.md` with features, setup steps, and screenshots.
- [ ] **Day 35 — Deploy Live Online**
  - Deploy your Django app (Render / PythonAnywhere / Railway) so anyone can open your live link!

---

## Phase 5: APIs, Interview Prep & Applying (Days 36–45)
*Goal: Add backend API skills, sharpen interview answers, and start applying with confidence.*

- [ ] **Days 36–38 — Django REST Framework (DRF) Basics**
  - Learn: REST APIs, HTTP status codes (`200`, `201`, `400`, `401`, `404`), `Serializers`, `APIView` / `ModelViewSet`, testing with browser/Postman.
  - Build: JSON API endpoints for your project.
- [ ] **Days 39–40 — Core Interview Prep (Python + Web + SQL + Django)**
  - Practice explaining: `GET` vs `POST`, MVT vs MVC, ORM vs raw SQL, authentication vs authorization, lists vs dicts/tuples, basic SQL queries.
- [ ] **Days 41–42 — Resume + GitHub + LinkedIn Polish**
  - Clean 1-page resume highlighting your deployed project link + GitHub repo + tech stack.
- [ ] **Days 43–45 — Daily Applications + Keep Building**
  - Apply daily to **Web Developer Intern / Trainee / Junior Python-Django** openings while building small improvements or a 2nd mini API project.
