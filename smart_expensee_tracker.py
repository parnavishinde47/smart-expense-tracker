import tkinter as tk
from tkinter import messagebox
from datetime import datetime 
# Global list to store expenses 
expenses = []

#funtion to add exxpensse 
def add_expense():
    amount = amount_entry.get()
    category = category_entry.get()
    date = date_entry.get()

    if not amount or not category or not date:
        messagebox.showwarning("Input Error" , "Please fill in all fields.")
        return
    try:
        amount = float(amount)
        datetime.strptime(date,"%Y-%m-%d")
    except ValueError:
        messagebox.showwarning("Format Error", "Enter valid date(YYYY-MM-DD).")
        return

    new_expenses = {"Amount": amount, "category": category, "Date": date}
    expenses.append(new_expenses)

    update_listbox()
    clear_entries()

def update_listbox():
    listbox.delete(0,tk.END)
    for exp in expenses:
        display = f"{exp['Date']} | {exp['category']}"
        listbox.insert(tk.END,display) 

def clear_entries():
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    date_entry.delete(0, tk.END)

# ==== GUI Setup ====
root = tk.Tk()
root.title("💰 Expense Tracker")
root.geometry("400x450")
root.configure(bg="#f0f8ff")

tk.Label(root, text="Add New Expense", font=("Arial", 14, "bold"), bg="#f0f8ff").pack(pady=10)

tk.Label(root, text="Amount (₹):", bg="#f0f8ff").pack()
amount_entry = tk.Entry(root, font=("Arial", 12))
amount_entry.pack(pady=2)

tk.Label(root, text="Category (e.g., Food, Travel):", bg="#f0f8ff").pack()
category_entry = tk.Entry(root, font=("Arial", 12))
category_entry.pack(pady=2)

tk.Label(root, text="Date (YYYY-MM-DD):", bg="#f0f8ff").pack()
date_entry = tk.Entry(root, font=("Arial", 12))
date_entry.pack(pady=2)

tk.Button(root, text="Add Expense", command=add_expense, width=25, bg="#d0e8f2").pack(pady=10)

tk.Label(root, text="Expense History:", bg="#f0f8ff").pack(pady=5)
listbox = tk.Listbox(root, width=45, height=10, font=("Arial", 10))
listbox.pack()

root.mainloop()      
