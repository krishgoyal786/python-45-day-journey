# Day 13: Bootstrap 5 (Fast, Clean UI for Backend Devs)

Welcome to **Day 13**!  
Yesterday on **Day 12**, you wrote **226 lines of CSS** in `style.css` to make a navbar, cards, buttons, and mobile view.  
Today you use **Bootstrap 5** — a free pre-made CSS toolbox that gives you all of that with **just HTML class names** and **0 lines of custom CSS**!

> **Why this matters for Django:** Backend developers use Bootstrap 5 to build clean dashboards, forms, navbars, and alert messages in half the time.

---

## Step 1: Connect Bootstrap 5 (1 Line in `<head>`, 1 Line Before `</body>`)

You don't need to download anything — you load Bootstrap from a **CDN** (a fast link on the internet):

- Inside `<head>`: the Bootstrap **CSS** `<link>` (for layout, colors, buttons, cards, forms, tables).
- Before `</body>`: the Bootstrap **JS** `<script>` (so the mobile menu button and dismissible alert button work).

*(Both are already added in [index.html](./index.html)!)*

---

## The 4 Bootstrap Concepts You'll Use Most

### 1. Grid System (`container` → `row` → `col-md-4`)
Bootstrap splits every row into **12 equal slices**:
- `col-md-4` = takes **4 of 12** slices → **3 equal cards per row** on laptops (`4 + 4 + 4 = 12`).
- On phones (smaller than `md` = `768px`), they **automatically stack vertically**—no `@media` query needed!
- `g-4` = adds clean spacing (`gap`) between cards.

```html
<div class="row g-4">
  <div class="col-md-4">Card 1</div>
  <div class="col-md-4">Card 2</div>
  <div class="col-md-4">Card 3</div>
</div>
```

### 2. Ready-Made Buttons & Alerts
Instead of writing `.btn { padding: ...; background-color: ...; }`:
- `btn btn-primary` (blue), `btn btn-outline-secondary` (outline), `btn btn-success` (green)
- `alert alert-primary` (info banner), `alert alert-success` (success message — just like Django `messages`!)

### 3. Cards (`card` + `card-body`)
```html
<div class="card shadow-sm">
  <div class="card-body">
    <h5 class="card-title">Title</h5>
    <p class="card-text">Some quick text.</p>
  </div>
</div>
```

### 4. Clean Forms (`form-label`, `form-control`, `form-select`)
Every input immediately gets full width, clean borders, padding, and a blue focus ring.

---

## Today's Build: Roadmap Dashboard + Study Log Form

Open [index.html](./index.html) in your browser:
```powershell
start .\day-13-bootstrap\index.html
```

*(Note: Since Bootstrap loads from a CDN, you need an internet connection to see the styling.)*

### Quick One-Change Experiments to Try
1. **Grid width:** Change `col-md-4` to `col-md-6` on one card → watch it take **half** the row (6 of 12 slices)!
2. **Button color:** Change `btn-primary` to `btn-success` (green) or `btn-dark` (black) on the Save button.
3. **Alert color:** Change `alert-info` to `alert-warning` or `alert-success`.
4. **Mobile test:** Press **`F12` → `Ctrl + Shift + M`** (`500px` wide) → watch the navbar collapse into a **hamburger menu button** and the 3 cards stack automatically!
