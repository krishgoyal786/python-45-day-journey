# Day 11: CSS3 Basics (Colors, Fonts, Box Model)

Welcome to **Day 11**!  
On Days 9 and 10, you built **HTML** pages—the *skeleton* of a website. Today, you add **CSS** (*Cascading Style Sheets*)—the *visual design* (colors, fonts, spacing, borders, and layout).

> **Why this matters for Django:** Every template (`base.html`, `index.html`) you build in Django will link to a `.css` file (served as a "static file" on Day 20) to look clean and professional instead of plain black-on-white Times New Roman.

---

## Concept 1: Linking `style.css` to HTML

The cleanest way to use CSS is to keep it in its own `.css` file and link it inside your HTML `<head>`:

```html
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Krish Goyal — Styled Profile</title>
  <link rel="stylesheet" href="./style.css" />
</head>
```

- **`rel="stylesheet"`** tells the browser this linked file contains CSS rules.
- **`href="./style.css"`** points to `style.css` in the same folder as `index.html`.

---

## Concept 2: CSS Selectors (Picking *What* to Style)

Every CSS rule has a **selector** and a **declaration block** `{ property: value; }`:

```css
/* 1. Element selector — styles ALL <p> tags */
p {
  color: #334155;
  line-height: 1.6;
}

/* 2. Class selector (starts with .) — reusable across many elements */
.card {
  background-color: #ffffff;
  padding: 24px;
}

/* 3. ID selector (starts with #) — targets one unique element */
#about {
  border-left: 4px solid #2563eb;
}

/* 4. Pseudo-class — styles an element on mouse hover */
.btn:hover {
  background-color: #1d4ed8;
}
```

**Rule of thumb:** Use **classes** (`.card`, `.btn`) for 90% of your styling because you can reuse them on multiple elements.

---

## Concept 3: Colors & Fonts

### Colors
You can write colors in CSS using:
- **Named colors:** `white`, `navy`, `tomato`
- **Hex codes:** `#2563eb` (blue), `#0f172a` (dark slate), `#f8fafc` (soft light gray)
- **RGBA (with transparency):** `rgba(15, 23, 42, 0.08)` (used for subtle shadows)

Common color properties:
- `color` → text color
- `background-color` → background fill behind the element

### Fonts (Typography)
```css
body {
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 16px;
  line-height: 1.6;
}
```
- `font-family` lists fallback fonts from left to right (if the first isn't installed, the browser uses the next).
- `line-height: 1.6` adds comfortable breathing room between lines of text.

---

## Concept 4: The CSS Box Model (Most Important CSS Concept!)

Every single HTML element is a **rectangular box** made of 4 layers from inside out:

```text
+---------------------------------------------------+
|                     MARGIN                        |  <- Space OUTSIDE the border (pushes other boxes away)
|  +---------------------------------------------+  |
|  |                   BORDER                    |  |  <- The visible edge around the box
|  |  +---------------------------------------+  |  |
|  |  |               PADDING                 |  |  |  <- Space INSIDE the border (breathing room around content)
|  |  |  +---------------------------------+  |  |  |
|  |  |  |            CONTENT              |  |  |  |  <- Your text or image
|  |  |  +---------------------------------+  |  |  |
|  |  +---------------------------------------+  |  |
|  +---------------------------------------------+  |
+---------------------------------------------------+
```

```css
.card {
  padding: 24px;              /* Inside space */
  border: 1px solid #e2e8f0;  /* Edge */
  margin-bottom: 20px;        /* Outside space below this card */
  border-radius: 12px;        /* Rounded corners */
}
```

> **Pro tip:** Always put `* { box-sizing: border-box; }` at the top of your CSS! Without it, adding `padding` or `border` makes a `width: 300px` box grow wider than `300px`. With `border-box`, `width` stays predictable.

---

## Today's Build: Styled Personal Profile Page

Open [index.html](./index.html) in your browser:
```powershell
start .\day-11-css-basics\index.html
```
Compare how this looks to your unstyled [Day 9 page](../day-09-html/index.html)!

### Inspect the Box Model in Your Browser
1. Right-click any `.card` on the page and click **Inspect** (or press `F12`).
2. Look at the **Styles / Computed** panel on the right—Chrome/Edge shows a live colored Box Model diagram (`margin`, `border`, `padding`, `content`) when you hover over elements!

---

## Your Practice Task (Try in VS Code)

1. In **[style.css](./style.css)**:
   - Change the accent color `#2563eb` to a color you like (for example `#0d9488` teal or `#7c3aed` purple) in the header border, `#about` left border, and `.btn` buttons.
   - Experiment with `.card`: change `padding` to `32px` and `border-radius` to `16px`—save and press `F5` in the browser to see the difference.
2. Add one new class in **[style.css](./style.css)** called `.highlight`:
   - Give it a soft background color (`background-color: #eff6ff;`), `padding: 12px 16px;`, and `border-radius: 8px;`.
   - Apply `class="highlight"` to one `<p>` or `<li>` in **[index.html](./index.html)**.
3. Save both files (`Ctrl + S`) and refresh your browser (`F5`) to verify your changes!
