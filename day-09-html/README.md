# Day 9: How the Web Works + HTML5 Basics

Welcome to **Phase 2: Frontend Essentials**!  
In Phase 1, your Python programs lived inside the black terminal window. Today, you learn how **websites** actually work and build your first real webpage that opens in Chrome/Edge.

> **Why this matters for Django:** Every web app—no matter how advanced—ultimately sends **HTML** to the user's browser.

---

## Concept 1: How the Web Works (Client vs Server)

Whenever you open a website (like `github.com`), two computers talk to each other:

1. **Client (Your Browser — Chrome / Edge / Firefox):**
   - Asks for a page and displays it on your screen.
2. **Server (A Remote Computer running 24/7):**
   - Listens for requests, runs backend code (later, your **Python + Django** code!), and sends back a response (usually **HTML**).

### What is a URL?
A **URL** (Uniform Resource Locator) is just the **address** of a resource on the internet:
```text
https://github.com/krishgoyal786/python-45-day-journey
  │         │                   │
Protocol  Domain (Server)     Path (Which page/folder)
```

### HTTP (`GET` vs `POST`)
Browsers and servers speak a language called **HTTP** (or **HTTPS** when encrypted). Two methods you will use constantly:
- **`GET`** → *"Please **give** me this page/data."* (Used when you type a URL or click a link.)
- **`POST`** → *"Please **save/submit** this data."* (Used when you submit a login form or create a post.)

---

## Concept 2: HTML5 Basics (The Skeleton of Every Webpage)

**HTML** (*HyperText Markup Language*) uses **tags** wrapped in angle brackets `<tag>content</tag>` to give a page structure.

### Every HTML5 Page Has This Core Skeleton
```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Page Title (shows on browser tab)</title>
  </head>
  <body>
    <!-- Everything visible on the webpage goes inside <body> -->
  </body>
</html>
```
- **`<head>`** — Behind-the-scenes info (character set, mobile scaling, browser tab `<title>`). Not shown inside the page itself.
- **`<body>`** — Everything the visitor actually sees on the screen.

### Essential Tags for Today
| Tag | Meaning | Example |
|---|---|---|
| `<h1>` to `<h6>` | Headings (`<h1>` = biggest main title) | `<h1>Hi, I'm Krish</h1>` |
| `<p>` | Paragraph of text | `<p>Learning web development.</p>` |
| `<ul>` + `<li>` | Bullet list (Unordered List) | `<ul><li>Python</li></ul>` |
| `<ol>` + `<li>` | Numbered list (Ordered List) | `<ol><li>Step 1</li></ol>` |
| `<a href="...">` | Clickable link (`target="_blank"` opens new tab) | `<a href="https://github.com">GitHub</a>` |
| `<img src="..." alt="...">` | Image (`alt` shows if image can't load) | `<img src="photo.jpg" alt="My photo" width="150">` |
| `<hr>` | Horizontal divider line | `<hr>` |

---

## Today's Build: Personal Profile Webpage (`index.html`)

1. Open [index.html](./index.html) in this folder and read through the tags.
2. Open it in your browser from PowerShell:
   ```powershell
   start .\day-09-html\index.html
   ```
3. **Your Practice Task (Make It Yours!):**
   Edit [index.html](./index.html) and customize it with your own content:
   - Rewrite the **"About Me"** `<p>` paragraph in your own words
   - Add a new **"My Top 3 Roadmap Goals"** section (`<h2>` + `<ol>` with 3 `<li>` items)
   - Add one more clickable link (`<a>`) under **Links** (for example, `https://docs.python.org/3/` or `https://developer.mozilla.org/`)
   - Save the file and press **`F5`** in your browser to see your updates live!
