# Day 10: HTML Forms, Tables & Semantic Tags

Yesterday you built your first webpage (`day-09-html/index.html`).  
Today you learn **3 building blocks** that almost every real web app uses:

1. **Semantic Tags** (`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`) — give clear meaning to each part of your page.
2. **HTML Forms** (`<form>`, `<label>`, `<input>`, `<button>`) — how users send data (signup, login, contact, search) to a backend server.
3. **HTML Tables** (`<table>`, `<tr>`, `<th>`, `<td>`) — how structured rows and columns (timetables, price lists, database records) are displayed.

> **Why this matters for Django:** Every signup page, login page, and "Add Note / Task" page in Django is an HTML `<form>`!

---

## Concept 1: Semantic Tags (Clean Page Layout)

Instead of dumping everything straight inside `<body>`, semantic tags label **what each section is**:

```html
<header>Top banner & page title</header>
<nav>Navigation links between pages</nav>
<main>
  <section>Main content area</section>
</main>
<footer>Copyright or bottom info</footer>
```

They don't add colors yet (that's **Day 11: CSS**), but they keep your HTML organized and help search engines and screen readers understand your page.

---

## Concept 2: HTML Forms (`<form>`, `<label>`, `<input>`, `<button>`)

A `<form>` collects user input:

```html
<form action="" method="post">
  <label for="username">Full Name:</label>
  <input type="text" id="username" name="username" required />

  <button type="submit">Register</button>
</form>
```

### 3 Important Attributes on `<input>`
1. **`type`** — controls the input box (`text`, `email`, `password`, `number`, `date`, `url`).
2. **`id`** + **`<label for="...">`** — connects the label to the box (clicking the label automatically focuses the input!).
3. **`name`** — the **key** sent to the backend server (in Django later, you'll read it with `request.POST["username"]`—just like a Python dictionary!).

---

## Concept 3: HTML Tables (`<table>`, `<tr>`, `<th>`, `<td>`)

Tables work row by row:
- `<table>` — starts the table
- `<thead>` / `<tbody>` — header section vs data rows
- `<tr>` — **Table Row**
- `<th>` — **Table Header** cell (bold & centered by default)
- `<td>` — **Table Data** cell

```html
<table border="1" cellpadding="8">
  <thead>
    <tr>
      <th>Day</th>
      <th>Topic</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Day 9</td>
      <td>HTML5 Basics</td>
    </tr>
  </tbody>
</table>
```

---

## Today's Build (2 Linked Pages!)

Open both pages in your browser:
```powershell
start .\day-10-html-forms-tables\registration.html
```
Notice how the `<nav>` links at the top let you click between **[registration.html](./registration.html)** and **[timetable.html](./timetable.html)**!

### Your Practice Task (Try in VS Code)
1. In **[registration.html](./registration.html)**:
   - Add one new form field: **GitHub Profile URL** (`type="url"`, `id="github"`, `name="github"`), with a matching `<label for="github">`.
2. In **[timetable.html](./timetable.html)**:
   - Add **2 more rows (`<tr>...</tr>`)** inside `<tbody>` for your own week/study schedule (e.g., Saturday and Sunday, or your college classes).
3. Save both files (`Ctrl + S`) and press **`F5`** in your browser to test your new field and rows!
