# Budget-expense-tracker
A Budget &amp; Expense Tracker built using Python, FastAPI, SQLite, Jinja2, HTML, CSS and JavaScript to manage income, expenses and transactions.
# 💰 Budget & Expense Tracker

## 📌 Project Overview

The **Budget & Expense Tracker** is a web-based application developed using Python FastAPI and SQLite.

It helps users manage their income and expenses, track financial transactions, and calculate their remaining balance through a simple and user-friendly interface.

The application supports CRUD operations (Create, Read, Update, Delete), allowing users to manage their financial records efficiently.

## 🚀 Features

- ➕ Add income records.
- 💸 Add expense records.
- 📋 View all transactions.
- ✏️ Edit existing expense details.
- 🗑️ Delete expense records.
- 🗂️ Categorize expenses.
- 💰 Calculate total income.
- 📉 Calculate total expenses.
- 📊 Track remaining balance.
- 🗄️ Store financial records using SQLite.

## 🛠️ Technologies Used

| **Technology** | **Description** |
|---|---|
| Python | Backend programming language |
| FastAPI | Backend web framework |
| SQLite | Database management |
| Jinja2 | Dynamic template rendering |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| JavaScript | Client-side scripting |
| Pydantic | Data validation |

## 📂 Project Structure

```text
budget-expense/
│
├── main.py
│
├── frontend/
│   ├── templates/
│   │   ├── home.html
│   │   ├── add_expense.html
│   │   ├── add_income.html
│   │   └── transactions.html
│   │
│   └── static/
│       ├── style.css
│       └── script.js
│
└── README.md
```

*Note: Update the structure if your actual project folders or filenames are different.*

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Directory

```bash
cd budget-expense
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install Required Packages

```bash
pip install fastapi uvicorn jinja2 python-multipart
```

### Step 6: Run the Application

```bash
uvicorn main:app --reload
```

### Step 7: Open in Browser

```text
http://127.0.0.1:8000
```

## 🔄 CRUD Operations

| **Operation** | **Description** |
|---|---|
| Create | Add new income and expense records |
| Read | View all financial transactions |
| Update | Modify existing expense details |
| Delete | Remove expense records from the database |

## 📚 Concepts Implemented

- Python Fundamentals and Functions
- FastAPI Application Development
- HTTP Methods (GET and POST)
- CRUD Operations
- SQLite Database Connectivity
- SQL Queries (INSERT, SELECT, UPDATE, DELETE)
- HTML Forms and Form Handling
- Jinja2 Template Rendering
- Frontend and Backend Integration
- Financial Calculations
- Database Management

## 🎯 Project Objective

The main objective of this project is to simplify personal income and expense management while gaining practical experience in Python backend development, database connectivity, full-stack web application development, and CRUD operations.

## 👨‍💻 Author

**Mohd Parvez Musharraf**

Python Full Stack Developer | Backend Development Enthusiast

- **GitHub:** [parveztech](https://github.com/parveztech)
- **LinkedIn:** [Parvez Musharraf](https://www.linkedin.com/in/mohd-parvez-musharraf/)

---

⭐ If you find this project useful, feel free to explore the repository!

🚀 **Code. Learn. Build. Repeat.**
