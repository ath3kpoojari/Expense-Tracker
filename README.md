# Student Expense Tracker

A web app to record daily expenses, filter them by category and see a chart of where the money goes.

**Tech used:** Python, Flask, SQLite, HTML, CSS, JavaScript (Chart.js)

## Features
- Add, edit and delete expenses (full CRUD)
- Filter by category
- This-month total and category-wise doughnut chart
- Input validation (empty title, negative or non-numeric amount)

## How to run
```bash
# 1. Go into the project folder
cd expense-tracker

# 2. (Optional but good) make a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux

# 3. Install Flask
pip install -r requirements.txt

# 4. Run
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Project structure
```
expense-tracker/
├── app.py              # All backend code (routes + database)
├── templates/
│   ├── base.html       # Common layout (header, footer, messages)
│   ├── index.html      # Home page
│   └── edit.html       # Edit page
├── static/style.css    # Design
├── requirements.txt    # Libraries needed
└── README.md
```

## How it works
Browser -> Flask route -> SQL query on SQLite -> HTML template -> Browser

| Page / action | Route | SQL used |
|---|---|---|
| Home page | `GET /` | `SELECT`, `SUM`, `GROUP BY` |
| Add | `POST /add` | `INSERT` |
| Edit | `GET/POST /edit/<id>` | `SELECT`, `UPDATE` |
| Delete | `POST /delete/<id>` | `DELETE` |

## Future improvements
- User login (each student sees only their data)
- Monthly budget limit with a warning
- Export to CSV

- <img width="1151" height="910" alt="Screenshot 2026-12-09 151719" src="https://github.com/user-attachments/assets/76c59343-0838-4b65-afdf-fc7d7bc5f74e" />

