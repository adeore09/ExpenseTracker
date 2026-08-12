import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from commands.add import add_expense
from commands.delete import delete_expense
from commands.summary import show_summary
from datetime import datetime
from commands.utils import read_expenses


def open_add_expense(refresh_callback):
    app_window = tk.Toplevel()
    app_window.title('Add Expense')
    app_window.geometry('600x500')

    tk.Label(app_window, text = 'Category').pack()
    category_entry = tk.Entry(app_window)
    category_entry.pack()

    tk.Label(app_window, text = 'Description').pack()
    description_entry = tk.Entry(app_window)
    description_entry.pack()

    tk.Label(app_window, text = 'Amount').pack()
    amount_entry = tk.Entry(app_window)
    amount_entry.pack()

    def submit_expense():
        category = category_entry.get()
        description = description_entry.get()
        amount = float(amount_entry.get())

        add_expense(category, description, amount)
        refresh_callback()
        app_window.destroy()

    tk.Button(
        app_window,
        text = 'Submit',
        command = submit_expense
    ).pack()



def open_delete_expense(refresh_callback):
    app_window = tk.Toplevel()
    app_window.title('Delete Expense')
    app_window.geometry('600x500')

    tk.Label(app_window, text = 'Expense ID').pack()
    id_entry = tk.Entry(app_window)
    id_entry.pack()

    def delete_id():
        try:
            expense_id = int(id_entry.get())
        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "ID must be an integer or The ID does not exist"
            )
            return

        delete_expense(expense_id)
        refresh_callback()
        app_window.destroy()

    tk.Button(
        app_window,
        text = 'Delete',
        command = delete_id
    ).pack()


def open_show_summary():
    app_window = tk.Toplevel()
    app_window.title('Show Summary')
    app_window.geometry('600x500')

    tk.Label(app_window, text = 'Month').pack()
    month_text = tk.Entry(app_window)
    month_text.pack()

    text_widget = tk.Text(app_window, height=5, width=40)
    text_widget.pack()

    def summary():
        try:
            month = int(month_text.get())
        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Month should be between 1 and 12"
            )
            return
        if not 1 <= month <= 12:
            messagebox.showerror(
                "Invalid Month",
                "Month should be between 1 and 12"
            )
            return




        result = show_summary(month)

        text_widget.delete("1.0", tk.END)
        text_widget.insert(tk.END, result)

    tk.Button(
        app_window,
        text = 'Summary',
        command = summary
    ).pack()
