# 💰 Expense Tracker

A simple desktop Expense Tracker built with Python.  
The project started as a command-line application and was extended with a user-friendly graphical interface using Tkinter and ttkbootstrap.

The application allows users to add, delete, view, and summarize expenses while storing the data locally in a JSON file.

---

## 📸 Overview

The application provides a simple dashboard containing:

- Total amount spent
- Monthly spending
- Total number of transactions
- Average expense
- Expense table with transaction details

Users can also add and delete expenses through the graphical interface.

---

## ✨ Features

### 📊 Dashboard
- Total amount spent
- Current month's spending
- Total number of transactions
- Average expense

### ➕ Add Expense
Add a new expense with:
- Category
- Description
- Amount

### 🗑️ Delete Expense
Delete an existing expense using its unique Expense ID.

### 📋 Expense Table
View all recorded expenses in a structured table containing:

| Field | Description |
|---|---|
| Expense ID | Unique identifier |
| Date | Date the expense was added |
| Category | Expense category |
| Description | Description of the expense |
| Amount | Amount spent |

### 📅 Monthly Summary
View expense summaries filtered by month.

### 💾 Local Data Storage
Expenses are stored locally in a JSON file, so no external database is required.

### 🖥️ Graphical User Interface
The application uses Tkinter and ttkbootstrap to provide a desktop GUI.

### 💻 Command Line Interface
The original project also includes a CLI for managing expenses directly from the terminal.

---

## 🛠️ Technologies Used

- **Python**
- **Tkinter**
- **ttkbootstrap**
- **Rich**
- **JSON**
- **argparse**

---

## 📁 Project Structure

```text
ExpenseTracker/
│
├── commands/
│   ├── add.py
│   ├── delete.py
│   ├── list.py
│   ├── summary.py
│   └── utils.py
│
├── functions/
│   └── open.py
│
├── expenses.json
│
├── gui.py
├── main.py
│
├── pyproject.toml
├── requirements.txt
└── README.md
