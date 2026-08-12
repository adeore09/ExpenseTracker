import tkinter as tk
import ttkbootstrap as ttk

from commands.utils import read_expenses
from datetime import datetime
from functions.open import open_add_expense, open_delete_expense, open_show_summary

expenses = read_expenses()

window = tk.Tk()
style = ttk.Style()

window.title('Expense Tracker')
window.geometry('800x500')

main_frame = ttk.Frame(window, padding=20)
main_frame.pack(fill=tk.BOTH, expand=True)

style.configure('My.TButton',
                font=('Arial', 12),
                foreground='black',
                background='#333333',
                padding=10)

header = ttk.Frame(main_frame)
header.pack(fill=tk.X, pady=(0,20))

title = ttk.Label(
    header,
    text='Expense Tracker',
    font=('Outfit', 24, 'bold')
)
title.pack(anchor='w')

subtitle = ttk.Label(
    header,
    text='Track and manage your Expenses',
    font= ('Outfit', 12)
)
subtitle.pack(anchor='w')

stats_frame = ttk.Frame(main_frame)
stats_frame.pack(fill=tk.X, pady=(0,20))
stats_frame.columnconfigure(0, weight=1)
stats_frame.columnconfigure(1, weight=1)
stats_frame.columnconfigure(2, weight=1)

total_spent = sum(expense['amount'] for expense in expenses)
transaction_count = len(expenses)
now = datetime.now()
monthly_expense = [
    expense for expense in expenses
    if (
            datetime.fromisoformat(expense['date']).month == now.month
            and
            datetime.fromisoformat(expense['date']).year == now.year
    )
]
monthly_total = sum(expense['amount'] for expense in monthly_expense)

average_count = total_spent / transaction_count if transaction_count > 0 else 0

total_card = ttk.Frame(stats_frame, padding=15)
total_card.grid(row=0, column=0, padx=5, sticky='ew')

ttk.Label(
    total_card,
    text='Total Spent',
    font= ('Outfit', 12, 'bold')
).pack(anchor='w')

total_value = ttk.Label(
    total_card,
    text=f'₹{total_spent:,.2f}',
    font= ('Outfit', 12, 'bold')
)

total_value.pack(anchor='w')

month_card = ttk.Frame(stats_frame, padding=15)
month_card.grid(row=0, column=1, padx=5, sticky='ew')

ttk.Label(
    month_card,
    text='Monthly Spent',
    font= ('Outfit', 12, 'bold')
).pack(anchor='w')

month_value = ttk.Label(
    month_card,
    text=f'₹{monthly_total:,.2f}',
    font= ('Outfit', 12, 'bold')
)

month_value.pack(anchor='w')

total_transaction_card = ttk.Frame(stats_frame, padding=15)
total_transaction_card.grid(row=0, column=2, padx=5, sticky='ew')

ttk.Label(
    total_transaction_card,
    text='Total No. of Transactions',
    font=('Outfit', 12, 'bold')
).pack(anchor='w')

transaction_value = ttk.Label(
    total_transaction_card,
    text=str(transaction_count),
    font=('Outfit',12,'bold')
)

transaction_value.pack(anchor='w')

average_card = ttk.Frame(stats_frame, padding=15)
average_card.grid(row=0, column=3, padx=5, sticky='ew')

ttk.Label(
    average_card,
    text='Average Spent',
    font= ('Outfit', 12, 'bold')
).pack(anchor='w')

average_value = ttk.Label(
    average_card,
    text=f'₹{average_count:.2f}',
    font=('Outfit', 12, 'bold')
)

average_value.pack(anchor='w')

button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=20)

add_button = ttk.Button(
    button_frame,
    text='Add Expense',
    bootstyle= 'primary',
    command=lambda: open_add_expense(refresh_data)
)
add_button.grid(row=0, column=0, padx=10, pady=10)

delete_button = ttk.Button(
    button_frame,
    text='Delete Expense',
    bootstyle= 'primary',
    command=lambda: open_delete_expense(refresh_data)
)
delete_button.grid(row=0, column=1, padx=10, pady=10)

summary_button = ttk.Button(
    button_frame,
    text='Summary',
    bootstyle= 'primary',
    command=open_show_summary
)
summary_button.grid(row=0, column=2, padx=10, pady=10)

exit_button = ttk.Button(
    button_frame,
    text='Exit',
    bootstyle= 'danger outline',
    command=window.destroy
)
exit_button.grid(row=0, column=3, padx=10, pady=10)


table_frame = ttk.Frame(main_frame)
table_frame.pack(fill=tk.BOTH, expand=True)

style.configure(
    'Treeview',
    font = ('Outfit', '10'),
    rowheight = 30
)

style.configure(
    'Treeview.Heading',
    font = ('Outfit', '10', 'bold')
)

tree = ttk.Treeview(
    table_frame,
    columns=('id', 'date', 'category', 'description', 'amount'),
    show='headings'
)
tree.heading('id', text='Expense ID')
tree.heading('date', text='Date')
tree.heading('category', text='Category')
tree.heading('description', text='Description')
tree.heading('amount', text='Amount')
tree.column('id', width=60, anchor='center')
tree.column('date', width=80, anchor='center')
tree.column('category', width=120, anchor='w')
tree.column('description', width=240, anchor='w')
tree.column('amount', width=120, anchor='w')
for expense in expenses:
    date = datetime.fromisoformat(expense['date']).strftime("%d/%m/%Y")
    amount = f"{expense['amount']:.2f}"
    tree.insert(
        "",
        tk.END,
        values=(
            expense['id'],
            date,
            expense['category'],
            expense['description'],
            amount
        )
    )
tree.pack(fill=tk.BOTH, expand=True)

def refresh_data():
    expenses = read_expenses()

    total_spent = sum(expense['amount'] for expense in expenses)

    now = datetime.now()
    monthly_expense = [
        expense for expense in expenses
        if (
                datetime.fromisoformat(expense['date']).month == now.month
                and
                datetime.fromisoformat(expense['date']).year == now.year
        )
    ]

    monthly_total = sum(expense['amount'] for expense in monthly_expense)

    transaction_count = len(expenses)

    average_count = total_spent / transaction_count if transaction_count > 0 else 0

    total_value.config(text=f'₹{total_spent:,.2f}')
    month_value.config(text=f'₹{monthly_total:,.2f}')
    transaction_value.config(text=str(transaction_count))
    average_value.config(text=f'₹{average_count:,.2f}')

    for item in tree.get_children():
        tree.delete(item)

    for expense in expenses:
        date = datetime.fromisoformat(
            expense['date']
        ).strftime("%d/%m/%Y")

        amount = f"{expense['amount']:.2f}"

        tree.insert(
            "",
            tk.END,
            values=(
                expense['id'],
                date,
                expense['category'],
                expense['description'],
                amount
            )
        )

window.mainloop()