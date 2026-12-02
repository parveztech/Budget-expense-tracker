
import sqlite3

from pathlib import Path
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field


# ==================================
# 1. FASTAPI APPLICATION
# ==================================

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

TEMPLATE_DIR = BASE_DIR / "frontend" / "templates"
STATIC_DIR = BASE_DIR / "frontend" / "static"

templates = Jinja2Templates(
    directory=str(TEMPLATE_DIR)
)

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


# ==================================
# 2. DATABASE CONNECTION
# ==================================

def get_connection():

    conn = sqlite3.connect(BASE_DIR / "budget.db")

    conn.row_factory = sqlite3.Row

    return conn


# ==================================
# 3. CREATE DATABASE TABLES
# ==================================

def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # Income table

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS income (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source TEXT NOT NULL,
            amount REAL NOT NULL,
            date TEXT NOT NULL

        )
    """)

    # Expenses table

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT

        )
    """)

    conn.commit()
    conn.close()


create_tables()


# ==================================
# 4. PYDANTIC MODELS
# ==================================

class Income(BaseModel):

    source: str
    amount: float = Field(gt=0)
    date: str


class Expense(BaseModel):

    title: str
    amount: float = Field(gt=0)
    category: str
    date: str
    description: str = ""


# ==================================
# 5. HOME / DASHBOARD
# ==================================

@app.get("/")
def home(request: Request):

    conn = get_connection()
    cursor = conn.cursor()

    # Total income

    cursor.execute(
        "SELECT SUM(amount) FROM income"
    )

    total_income = cursor.fetchone()[0] or 0

    # Total expenses

    cursor.execute(
        "SELECT SUM(amount) FROM expenses"
    )

    total_expenses = cursor.fetchone()[0] or 0

    # Remaining balance

    balance = total_income - total_expenses

    # Recent expenses

    cursor.execute("""
        SELECT * FROM expenses
        ORDER BY id DESC
        LIMIT 5
    """)

    recent_expenses = cursor.fetchall()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "total_income": total_income,
            "total_expenses": total_expenses,
            "balance": balance,
            "recent_expenses": recent_expenses
        }
    )


# ==================================
# 6. ADD EXPENSE PAGE
# ==================================

@app.get("/add-expense")
def add_expense_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="add_expense.html",
        context={}
    )


# ==================================
# 7. INSERT EXPENSE
# ==================================

@app.post("/expenses/add")
def add_expense(

    title: str = Form(...),
    amount: float = Form(...),
    category: str = Form(...),
    date: str = Form(...),
    description: str = Form("")

):

    expense = Expense(
        title=title,
        amount=amount,
        category=category,
        date=date,
        description=description
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, date, description)

        VALUES (?, ?, ?, ?, ?)
    """, (

        expense.title,
        expense.amount,
        expense.category,
        expense.date,
        expense.description

    ))

    conn.commit()
    conn.close()

    return RedirectResponse(
        "/",
        status_code=303
    )


# ==================================
# 8. ADD INCOME PAGE
# ==================================

@app.get("/add-income")
def add_income_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="add_income.html",
        context={}
    )


# ==================================
# 9. INSERT INCOME
# ==================================

@app.post("/income/add")
def add_income(

    source: str = Form(...),
    amount: float = Form(...),
    date: str = Form(...)

):

    income = Income(
        source=source,
        amount=amount,
        date=date
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO income
        (source, amount, date)

        VALUES (?, ?, ?)
    """, (

        income.source,
        income.amount,
        income.date

    ))

    conn.commit()
    conn.close()

    return RedirectResponse(
        "/",
        status_code=303
    )


# ==================================
# 10. VIEW ALL TRANSACTIONS
# ==================================

@app.get("/transactions")
def transactions(request: Request):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            title AS name,
            amount,
            category,
            date,
            description,
            'Expense' AS type

        FROM expenses

        UNION ALL

        SELECT
            id,
            source AS name,
            amount,
            'Income' AS category,
            date,
            '' AS description,
            'Income' AS type

        FROM income

        ORDER BY date DESC, id DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="transactions.html",
        context={
            "records": records
        }
    )


# ==================================
# 11. EDIT EXPENSE PAGE
# ==================================

@app.get("/expenses/edit/{expense_id}")
def edit_expense_page(

    request: Request,
    expense_id: int

):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    )

    expense = cursor.fetchone()

    conn.close()

    if expense is None:

        return RedirectResponse(
            "/transactions",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="add_expense.html",
        context={
            "expense": expense
        }
    )


# ==================================
# 12. UPDATE EXPENSE
# ==================================

@app.post("/expenses/update/{expense_id}")
def update_expense(

    expense_id: int,
    title: str = Form(...),
    amount: float = Form(...),
    category: str = Form(...),
    date: str = Form(...),
    description: str = Form("")

):

    expense = Expense(
        title=title,
        amount=amount,
        category=category,
        date=date,
        description=description
    )

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses

        SET title = ?,
            amount = ?,
            category = ?,
            date = ?,
            description = ?

        WHERE id = ?
    """, (

        expense.title,
        expense.amount,
        expense.category,
        expense.date,
        expense.description,
        expense_id

    ))

    conn.commit()
    conn.close()

    return RedirectResponse(
        "/transactions",
        status_code=303
    )


# ==================================
# 13. DELETE EXPENSE
# ==================================

@app.post("/expenses/delete/{expense_id}")
def delete_expense(expense_id: int):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    return RedirectResponse(
        "/transactions",
        status_code=303
    )
