import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import matplotlib.pyplot as plt

# ================= DATA =================

expenses = []
student_name = ""
monthly_budget = 0

DATA_FILE = "expenses_data.json"
REPORT_FILE = "expenses.txt"


# ================= SAVE JSON DATA =================

def save_data():
    data = {
        "student_name": student_name,
        "monthly_budget": monthly_budget,
        "expenses": expenses
    }

    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
    except Exception as error:
        messagebox.showerror("Error", f"Could not save data:\n{error}")


# ================= LOAD JSON DATA =================

def load_data(name):
    global expenses

    if not os.path.exists(DATA_FILE):
        return

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        if data.get("student_name", "").lower() == name.lower():

            answer = messagebox.askyesno(
                "Saved Data Found",
                "Previous expenses found!\nDo you want to load them?"
            )

            if answer:
                expenses = data.get("expenses", [])

                # Make sure loaded amounts are numbers
                for item in expenses:
                    item["amount"] = float(item["amount"])

    except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
        messagebox.showerror(
            "Loading Error",
            f"Could not load saved data:\n{error}"
        )


# ================= START CALCULATOR =================

def start_calculator():

    global student_name, monthly_budget

    name = name_entry.get().strip()
    budget = budget_entry.get().strip()

    if not name or not budget:
        messagebox.showwarning(
            "Missing Details",
            "Enter your name and monthly budget."
        )
        return

    try:
        budget = float(budget)

        if budget <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Budget",
            "Enter a valid budget greater than zero."
        )
        return

    student_name = name
    monthly_budget = budget

    # Load previous data before showing the expense screen
    load_data(student_name)

    start_frame.pack_forget()
    expense_frame.pack(fill="both", expand=True)

    welcome_label.config(
        text=f"Welcome, {student_name}!"
    )

    # IMPORTANT: Refresh history after loading JSON
    refresh_table()
    update_summary()


# ================= UPDATE SUMMARY =================

def update_summary():

    total = sum(item["amount"] for item in expenses)
    remaining = monthly_budget - total

    total_label.config(
        text=f"Total Expenses: ₹{total:.2f}"
    )

    remaining_label.config(
        text=f"Remaining Budget: ₹{remaining:.2f}",
        fg="red" if remaining < 0 else "green"
    )


# ================= REFRESH TABLE =================

def refresh_table():

    for row in expense_table.get_children():
        expense_table.delete(row)

    for index, item in enumerate(expenses):

        expense_table.insert(
            "",
            "end",
            iid=str(index),
            values=(
                item["category"],
                f"₹{item['amount']:.2f}"
            )
        )


# ================= ADD EXPENSE =================

def add_expense():

    category = category_box.get()
    amount_text = amount_entry.get().strip()

    if category == "Select Category":
        messagebox.showwarning(
            "Missing Category",
            "Select an expense category."
        )
        return

    try:
        amount = float(amount_text)

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Amount",
            "Enter a valid amount greater than zero."
        )
        return

    expenses.append({
        "category": category,
        "amount": amount
    })

    save_data()
    refresh_table()
    update_summary()

    amount_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Expense added and saved!"
    )


# ================= EDIT EXPENSE =================

def edit_expense():

    selected = expense_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Expense",
            "Select an expense to edit."
        )
        return

    index = int(selected[0])
    item = expenses[index]

    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Expense")
    edit_window.geometry("300x250")

    tk.Label(
        edit_window,
        text="Edit Expense",
        font=("Arial", 16, "bold")
    ).pack(pady=10)

    tk.Label(edit_window, text="Category").pack()

    edit_category = ttk.Combobox(
        edit_window,
        values=["Food", "Travel", "Shopping", "College", "Other"],
        state="readonly"
    )

    edit_category.set(item["category"])
    edit_category.pack(pady=5)

    tk.Label(edit_window, text="Amount").pack()

    edit_amount = tk.Entry(edit_window)
    edit_amount.insert(0, str(item["amount"]))
    edit_amount.pack(pady=5)

    def save_edit():

        try:
            amount = float(edit_amount.get())

            if amount <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Amount",
                "Enter a valid amount greater than zero."
            )
            return

        expenses[index] = {
            "category": edit_category.get(),
            "amount": amount
        }

        save_data()
        refresh_table()
        update_summary()

        edit_window.destroy()

        messagebox.showinfo(
            "Updated",
            "Expense updated successfully!"
        )

    tk.Button(
        edit_window,
        text="Save Changes",
        command=save_edit,
        bg="green",
        fg="white"
    ).pack(pady=15)


# ================= DELETE EXPENSE =================

def delete_expense():

    selected = expense_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Expense",
            "Select an expense to delete."
        )
        return

    index = int(selected[0])

    answer = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this expense?"
    )

    if answer:

        expenses.pop(index)

        save_data()
        refresh_table()
        update_summary()

        messagebox.showinfo(
            "Deleted",
            "Expense deleted successfully!"
        )


# ================= SAVE REPORT =================

def finish_report():

    total = sum(item["amount"] for item in expenses)
    remaining = monthly_budget - total

    try:
        with open(REPORT_FILE, "w") as file:

            file.write("STUDENT EXPENSE REPORT\n")
            file.write("========================\n\n")

            file.write(f"Student Name: {student_name}\n")
            file.write(f"Monthly Budget: ₹{monthly_budget:.2f}\n\n")

            file.write("EXPENSE HISTORY\n")
            file.write("------------------------\n")

            for item in expenses:
                file.write(
                    f"{item['category']} : ₹{item['amount']:.2f}\n"
                )

            file.write("\n")
            file.write(f"Total Expenses: ₹{total:.2f}\n")
            file.write(f"Remaining Budget: ₹{remaining:.2f}\n")

        save_data()

        messagebox.showinfo(
            "Report Saved",
            "Report saved successfully in expenses.txt!"
        )

    except OSError as error:
        messagebox.showerror("Error", str(error))


# ================= VIEW REPORT =================

def view_report():

    if not os.path.exists(REPORT_FILE):
        messagebox.showwarning(
            "No Report",
            "Save your report first."
        )
        return

    report_window = tk.Toplevel(root)
    report_window.title("Expense Report")
    report_window.geometry("450x450")

    text_area = tk.Text(report_window, font=("Consolas", 11))
    text_area.pack(fill="both", expand=True, padx=10, pady=10)

    with open(REPORT_FILE, "r") as file:
        text_area.insert(tk.END, file.read())

    text_area.config(state="disabled")


# ================= PIE CHART =================

def show_chart():

    if not expenses:
        messagebox.showwarning(
            "No Expenses",
            "Add expenses before viewing the chart."
        )
        return

    category_totals = {}

    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + item["amount"]
        )

    plt.figure(figsize=(7, 7))

    plt.pie(
        category_totals.values(),
        labels=category_totals.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Student Expense Distribution")
    plt.show()


# ================= MONTHLY SUMMARY =================

def show_monthly_summary():

    if not expenses:
        messagebox.showwarning(
            "No Expenses",
            "Add expenses to see the monthly summary."
        )
        return

    category_totals = {}

    for item in expenses:
        category = item["category"]
        category_totals[category] = (
            category_totals.get(category, 0) + item["amount"]
        )

    total = sum(category_totals.values())
    remaining = monthly_budget - total

    highest = max(category_totals, key=category_totals.get)
    lowest = min(category_totals, key=category_totals.get)

    summary_window = tk.Toplevel(root)
    summary_window.title("Monthly Summary")
    summary_window.geometry("400x400")

    tk.Label(
        summary_window,
        text="MONTHLY EXPENSE SUMMARY",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    tk.Label(
        summary_window,
        text=f"Student: {student_name}"
    ).pack(pady=5)

    tk.Label(
        summary_window,
        text=f"Total Expenses: ₹{total:.2f}"
    ).pack(pady=5)

    tk.Label(
        summary_window,
        text=f"Remaining Budget: ₹{remaining:.2f}"
    ).pack(pady=5)

    tk.Label(
        summary_window,
        text=f"Highest Spending: {highest}"
    ).pack(pady=5)

    tk.Label(
        summary_window,
        text=f"Lowest Spending: {lowest}"
    ).pack(pady=5)

    tk.Label(
        summary_window,
        text="Category-wise Expenses",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

    for category, amount in category_totals.items():
        tk.Label(
            summary_window,
            text=f"{category}: ₹{amount:.2f}"
        ).pack(pady=3)


# ================= MAIN WINDOW =================

root = tk.Tk()

root.title("Student Expense Calculator")
root.geometry("750x700")
root.configure(bg="#f0f4f8")


# ================= START SCREEN =================

start_frame = tk.Frame(root, bg="#f0f4f8")
start_frame.pack(fill="both", expand=True)

tk.Label(
    start_frame,
    text="STUDENT EXPENSE CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="#f0f4f8"
).pack(pady=40)

tk.Label(
    start_frame,
    text="Enter Student Name",
    bg="#f0f4f8"
).pack(pady=5)

name_entry = tk.Entry(start_frame, font=("Arial", 12), width=30)
name_entry.pack(pady=5)

tk.Label(
    start_frame,
    text="Enter Monthly Budget (₹)",
    bg="#f0f4f8"
).pack(pady=5)

budget_entry = tk.Entry(start_frame, font=("Arial", 12), width=30)
budget_entry.pack(pady=5)

tk.Button(
    start_frame,
    text="Start Calculator",
    command=start_calculator,
    font=("Arial", 12, "bold"),
    bg="#2563eb",
    fg="white",
    width=20
).pack(pady=25)


# ================= EXPENSE SCREEN =================

expense_frame = tk.Frame(root, bg="#f0f4f8")

welcome_label = tk.Label(
    expense_frame,
    text="",
    font=("Arial", 18, "bold"),
    bg="#f0f4f8"
)
welcome_label.pack(pady=10)


# Category

tk.Label(
    expense_frame,
    text="Select Category",
    bg="#f0f4f8"
).pack(pady=3)

category_box = ttk.Combobox(
    expense_frame,
    values=["Food", "Travel", "Shopping", "College", "Other"],
    state="readonly",
    width=25
)

category_box.set("Select Category")
category_box.pack(pady=5)


# Amount

tk.Label(
    expense_frame,
    text="Enter Amount (₹)",
    bg="#f0f4f8"
).pack(pady=3)

amount_entry = tk.Entry(
    expense_frame,
    font=("Arial", 11),
    width=28
)
amount_entry.pack(pady=5)


# Add Button

tk.Button(
    expense_frame,
    text="Add Expense",
    command=add_expense,
    bg="#16a34a",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
).pack(pady=10)


# Expense History

tk.Label(
    expense_frame,
    text="EXPENSE HISTORY",
    font=("Arial", 14, "bold"),
    bg="#f0f4f8"
).pack(pady=10)

expense_table = ttk.Treeview(
    expense_frame,
    columns=("Category", "Amount"),
    show="headings",
    height=8
)

expense_table.heading("Category", text="Category")
expense_table.heading("Amount", text="Amount")

expense_table.column("Category", width=250, anchor="center")
expense_table.column("Amount", width=250, anchor="center")

expense_table.pack(pady=5)


# Edit and Delete

button_frame = tk.Frame(expense_frame, bg="#f0f4f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Edit Expense",
    command=edit_expense,
    bg="#2563eb",
    fg="white",
    width=15
).pack(side="left", padx=10)

tk.Button(
    button_frame,
    text="Delete Expense",
    command=delete_expense,
    bg="#dc2626",
    fg="white",
    width=15
).pack(side="left", padx=10)


# Total and Remaining

total_label = tk.Label(
    expense_frame,
    text="Total Expenses: ₹0.00",
    font=("Arial", 12, "bold"),
    bg="#f0f4f8"
)
total_label.pack(pady=5)

remaining_label = tk.Label(
    expense_frame,
    text="Remaining Budget: ₹0.00",
    font=("Arial", 12, "bold"),
    fg="green",
    bg="#f0f4f8"
)
remaining_label.pack(pady=5)


# Other Buttons

feature_frame = tk.Frame(expense_frame, bg="#f0f4f8")
feature_frame.pack(pady=15)

tk.Button(
    feature_frame,
    text="Save Report",
    command=finish_report,
    bg="#16a34a",
    fg="white",
    width=17
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    feature_frame,
    text="View Report",
    command=view_report,
    bg="#2563eb",
    fg="white",
    width=17
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    feature_frame,
    text="Pie Chart",
    command=show_chart,
    bg="#9333ea",
    fg="white",
    width=17
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    feature_frame,
    text="Monthly Summary",
    command=show_monthly_summary,
    bg="#ea580c",
    fg="white",
    width=17
).grid(row=1, column=1, padx=5, pady=5)


# ================= RUN APPLICATION =================

root.mainloop()