# 💰 Smart Personal Finance Manager

## 📌 Project Overview

The **Smart Personal Finance Manager** is a console-based Python
application designed to help users manage their personal finances
efficiently. It allows users to track income and expenses, set monthly
budgets, monitor spending, and generate financial reports.

The application uses Python functions and text files to store and manage
financial records without requiring an external database.

## 🎯 Objectives

-   Track daily income and expenses.
-   Maintain transaction history.
-   Set and monitor monthly budgets.
-   Calculate total income, expenses, and remaining balance.
-   Generate category-wise expense reports.
-   Generate monthly financial reports.
-   Encourage better financial planning and savings habits.

## ✨ Features

### 1. Add Income

Allows users to enter an income amount and source. The transaction is
saved with the current date.

### 2. Add Expense

Allows users to record an expense amount and category.

### 3. View Transactions

Displays recorded income and expenses, including transaction type,
amount, category or source, and date.

### 4. Financial Summary

Displays total income, total expenses, remaining balance, and savings.

### 5. Set Monthly Budget

Allows users to set a monthly spending budget.

### 6. Check Monthly Budget

Calculates expenses for the current month and displays the remaining
budget. It also warns the user if the budget has been exceeded.

### 7. Category-wise Report

Groups expenses by category, such as Food, Rent, Travel, and Shopping.

### 8. Monthly Report

Generates a report for a selected month, including income, expenses, and
balance.

## 🛠️ Technologies Used

-   **Programming Language:** Python
-   **Modules:** `datetime`, `os`
-   **Data Storage:** Text files
-   **Interface:** Console-based application

## 📂 Project Structure

``` text
Smart-Personal-Finance-Manager/
│
├── main.py
├── finance_data.txt
├── budget.txt
└── README.md
```

The text files are created automatically when the application saves
data.

## ⚙️ Installation and Execution

### Step 1: Install Python

Download and install Python from [python.org](https://www.python.org/).

### Step 2: Open the Project Folder

Open a terminal in the project folder.

### Step 3: Run the Application

``` bash
python main.py
```

## 💾 Data Storage

This project uses text files to store information:

-   **`finance_data.txt`:** Stores income and expense transactions.
-   **`budget.txt`:** Stores the monthly budget amount.

Transaction records use the following pipe-separated format:

``` text
Income|50000|Salary|2026-11-30
Expense|2000|Food|2026-11-30
```

## 📋 Main Menu

``` text
SMART PERSONAL FINANCE MANAGER

1. Add Income
2. Add Expense
3. View Transactions
4. Financial Summary
5. Set Monthly Budget
6. Check Monthly Budget
7. Category-wise Report
8. Monthly Report
9. Exit
```

## ✅ Advantages

-   Easy to use and understand.
-   Does not require a database.
-   Saves transaction records in text files.
-   Helps users monitor their spending.
-   Generates financial summaries and reports.
-   Demonstrates practical Python programming concepts.

## ⚠️ Limitations

-   Console-based interface only.
-   No user authentication.
-   Data is stored in plain text files.
-   No automatic bank transaction integration.
-   The budget is a single stored amount and is not maintained
    separately for each month.

## 🚀 Future Enhancements

-   Add a graphical user interface using Tkinter.
-   Add user login and authentication.
-   Generate graphical financial reports.
-   Add savings goal tracking.
-   Provide smart spending suggestions.
-   Export financial reports to PDF or Excel.
-   Maintain separate budgets for different months.

## 🎓 Conclusion

The Smart Personal Finance Manager is a simple Python application that
helps users manage income, expenses, and monthly budgets. It
demonstrates the practical use of Python concepts such as functions,
loops, conditional statements, dictionaries, exception handling,
modules, and file handling.

The project provides a foundation for developing more advanced personal
finance management applications.

------------------------------------------------------------------------

**Developed using Python 🐍**
