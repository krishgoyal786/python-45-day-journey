# Day 12: CSS Flexbox & Responsive Design

Welcome to **Day 12**!  
Yesterday on Day 11, all your `.card` boxes stacked **top to bottom** (one below another).  
Today you learn **Flexbox** (to place items **side by side** in a neat row) and **Media Queries** (so your page automatically switches to a clean mobile layout on phones).

> **Why this matters for Django:** Every modern website has a top navigation bar (logo on the left, links on the right) and cards side by side on desktop that stack cleanly on mobile phones.

---

## Concept 1: Flexbox (`display: flex`)

Normally, HTML `<section>` and `<div>` boxes stack vertically.  
When you put `display: flex;` on a **parent container**, all of its **direct children** immediately line up **side by side in a row**!

```css
.projects-grid {
  display: flex;   /* Put child cards side by side */
  gap: 20px;       /* Space between each card */
}

.project-card {
  flex: 1;         /* Make all 3 cards equal width */
}
```

### The 4 Flexbox Properties You Will Use Most
1. **`display: flex;`** → Turns a parent box into a flex row.
2. **`gap: 20px;`** → Adds even spacing *between* child items (much cleaner than adding margins to each item).
3. **`justify-content`** → Controls **left-to-right** alignment:
   - `space-between` → pushes first item to the left edge and last item to the right edge (perfect for navbars!).
   - `center` → centers items horizontally.
4. **`align-items`** → Controls **top-to-bottom** alignment:
   - `center` → lines items up vertically along the middle.

---

## Concept 2: Responsive Design (`@media` Queries)

Three cards side by side look great on a laptop, but on a narrow phone screen they would look squished.  
A **media query** lets you write a CSS rule that **only turns on when the screen is small**:

```css
/* Runs ONLY when screen width is 768px or smaller (tablets & phones) */
@media (max-width: 768px) {
  .projects-grid {
    flex-direction: column; /* Stack cards top-to-bottom again */
  }
}
```

Think of `@media (max-width: 768px)` as an `if` statement in CSS:  
> *"If the screen is 768px wide or narrower, stack the navbar and cards vertically."*

---

## Today's Build: Responsive Portfolio Landing Page

Open [index.html](./index.html) in your browser:
```powershell
start .\day-12-css-flexbox-responsive\index.html
```

### Test Mobile Responsiveness in Your Browser
1. Press **`F12`** in Chrome or Edge to open DevTools.
2. Click the **Toggle Device Toolbar** icon (looks like a tiny phone & tablet, or press **`Ctrl + Shift + M`**).
3. Drag the screen width narrower and wider—watch the **navbar** and **3 project cards** switch between a **3-column row** (desktop) and a **1-column stack** (mobile)!

---

## Your Practice Task (Try in VS Code)

1. In **[index.html](./index.html)**:
   - Update the Hero section bio `<p class="hero-text">` in your own words.
   - Add a **4th project card** inside `<div class="projects-grid">` (for example, your **Day 6 Number Guessing Game** or **Day 10 Study Timetable**) and see how `flex: 1;` automatically shares the row width!
2. In **[style.css](./style.css)**:
   - Try changing `.nav-container` `justify-content: space-between;` to `justify-content: center;` temporarily (save and press `F5`) to see how `justify-content` moves items, then switch it back to `space-between`.
   - Change the button/accent color or add `flex-wrap: wrap;` to `.projects-grid` if you want cards to wrap cleanly at medium screen sizes.
3. Save both files (`Ctrl + S`) and refresh your browser (`F5`)!
