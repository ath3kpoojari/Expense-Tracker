# Study Guide: Understand Your Project in 1 Evening

Read this after running the project once. The goal is that you can explain every part.

---

## 1. Your 5-line project summary (say this in the review)
1. **Problem:** Students lose track of daily spending.
2. **Solution:** I built a web app where you add expenses and see totals and a chart.
3. **Tech:** Python with Flask for the backend, SQLite for the database, HTML/CSS/JavaScript for the frontend.
4. **My work:** I designed the database table, wrote the CRUD routes, added validation and the chart.
5. **Next:** I want to add login, so each user has private data, and a monthly budget alert.

---

## 2. Key ideas in easy words

**Flask:** a small Python library that turns Python functions into web pages.
`@app.route("/")` means: when someone opens `/`, run the function below it.

**SQLite:** a database stored in one file (`expenses.db`). No server needed.

**CRUD:** Create, Read, Update, Delete. These are the four basic things every app does with data.
- Create = `INSERT`, Read = `SELECT`, Update = `UPDATE`, Delete = `DELETE`

**Template (Jinja):** an HTML file with blanks. Flask fills the blanks with data.
`{{ e.title }}` prints a value. `{% for e in expenses %}` loops.

**GET vs POST:**
- GET = just fetch a page (open the home page).
- POST = send data to change something (add or delete).

**Redirect:** after a POST, we send the user back to the home page so refreshing does not add the entry twice.

**`?` in SQL (parameterized query):** `WHERE id = ?` with a value passed separately. This stops **SQL injection** (hackers typing SQL into your form). Always do this.

**Validation:** checking user input before saving. Never trust form data.

**GROUP BY:** groups rows by a column. `SUM(amount) GROUP BY category` gives the total per category, which feeds the chart.

---

## 3. Code walkthrough (what each part of `app.py` does)
| Part | What it does |
|---|---|
| `get_db()` | Opens a connection to the database |
| `init_db()` | Creates the table the first time |
| `validate()` | Checks title, amount, category and date |
| `index()` | Reads expenses, calculates totals, sends data to the page |
| `add()` | Validates then inserts a new row |
| `edit()` | Shows the form (GET) and saves changes (POST) |
| `delete()` | Removes a row |

---

## 4. Questions they may ask (with simple answers)

**Q: Why Flask and not Django?**
Flask is lightweight and good for a small project. Django has more built-in features but is heavier.

**Q: Why SQLite?**
It needs no setup and is perfect for a small single-user app. For many users I would move to MySQL or PostgreSQL.

**Q: What is the primary key in your table?**
`id`. It is unique for each expense and auto-increments.

**Q: How do you stop SQL injection?**
I use parameterized queries with `?`, so user input is never joined directly into the SQL string.

**Q: What happens if the user enters a negative amount?**
The `validate()` function rejects it and shows an error message.

**Q: What is the difference between GET and POST?**
GET reads data, POST sends data to change something.

**Q: How would you add user login?**
Add a `users` table, store hashed passwords, add a `user_id` column to `expenses`, and use Flask sessions to track who is logged in.

**Q: How does the chart get its data?**
A SQL `GROUP BY` query in Python, passed through Jinja into JavaScript, then Chart.js draws it.

**Q: What would you improve?**
Login, budget alerts, CSV export, and deployment online.

**Q: What was the hardest part?**
Be honest. A good true answer: connecting the Python data to the JavaScript chart, or understanding GET vs POST.

---

## 5. Put it on GitHub (do this tomorrow)
1. Create a free account at github.com and make a new repository called `expense-tracker`.
2. In the project folder, run:
```bash
git init
git add .
git commit -m "Expense tracker: Flask + SQLite"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/expense-tracker.git
git push -u origin main
```
3. Open the repo link in a browser tab for the review.

---

## 6. Small changes to make it truly yours (30-45 minutes)
Do at least one, so you can say "I added this myself". Reviewers can tell.
- Change the categories list in `app.py` to match your life.
- Change the colours in `style.css` (edit the `--primary` colour at the top).
- Add a `notes` column (SQL: `ALTER TABLE` or edit `init_db`) and a field in the form.
- Show the **highest expense** on the home page with `SELECT MAX(amount)`.
- Rename the app and add your name in the footer.

If you delete `expenses.db`, the app creates a fresh one on the next run.

---

## 7. More project ideas for later (same level)
| Idea | What you learn |
|---|---|
| To-do list app | CRUD, status fields |
| Quiz app | Lists, scoring, JSON |
| Library or book manager | Tables, search |
| Weather app (API) | Calling APIs, JSON |
| URL shortener | Hashing, redirects |
| Portfolio website | HTML, CSS, GitHub Pages |
