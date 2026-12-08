print("======================================")
print("      STUDENT EXPENSE CALCULATOR")
print("======================================")

# Student Details
name = input("Enter your name: ")

print("\nWelcome", name)

# Monthly Budget
while True:
    try:
        budget = int(input("\nEnter your monthly budget: "))

        if budget <= 0:
            print("Please enter an amount greater than zero.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# Store Expenses
expenses = []

while True:

    print("\n------ EXPENSE CATEGORIES ------")
    print("1. Food")
    print("2. Travel")
    print("3. Shopping")
    print("4. College")
    print("5. Other")

    category_choice = input("Select category (1-5): ")

    if category_choice == "1":
        category = "Food"

    elif category_choice == "2":
        category = "Travel"

    elif category_choice == "3":
        category = "Shopping"

    elif category_choice == "4":
        category = "College"

    elif category_choice == "5":
        category = "Other"

    else:
        print("Invalid category! Try again.")
        continue

   while True:
    try:
        amount = int(input("Enter expense amount: "))

        if amount <= 0:
            print("Please enter an amount greater than zero.")
        else:
            break

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    if amount <= 0:
        print("Please enter an amount greater than zero.")
        continue

    expenses.append([category, amount])

    choice = input("\nDo you want to add another expense? (yes/no): ")

    if choice.lower() == "no":
        break

# Calculate Total Expenses
print("\n========== EXPENSE HISTORY ==========")

for i, expense in enumerate(expenses, start=1):
    print(i, ".", expense[0], "- Rs.", expense[1])
total_expenses = 0

print("\n======================================")
print("          EXPENSE SUMMARY")
print("======================================")

print("Student Name:", name)
print("Monthly Budget: Rs.", budget)

for expense in expenses:
    print(expense[0], ":", "Rs.", expense[1])
    total_expenses = total_expenses + expense[1]

# Calculate Remaining Balance
# Category-wise Expense Summary

print("\n========== CATEGORY SUMMARY ==========")

categories = ["Food", "Travel", "Shopping", "College", "Other"]

for cat in categories:
    category_total = 0

    for expense in expenses:
        if expense[0] == cat:
            category_total += expense[1]

    print(cat, ": Rs.", category_total)
remaining_balance = budget - total_expenses

print("--------------------------------------")
print("Total Expenses: Rs.", total_expenses)
print("Remaining Balance: Rs.", remaining_balance)

# Budget Warning
if remaining_balance > 0:
    print("\nGood job! You are within your budget.")

elif remaining_balance == 0:
    print("\nYour entire budget has been used.")

else:
    print("\nALERT! You have exceeded your budget.")
    # Save Expenses to File

with open("expenses.txt", "w") as file:
    file.write("STUDENT EXPENSE REPORT\n")
    file.write("========================\n")
    file.write("Student Name: " + name + "\n")
    file.write("Monthly Budget: Rs. " + str(budget) + "\n\n")

    for expense in expenses:
        file.write(expense[0] + " : Rs. " + str(expense[1]) + "\n")

    file.write("\nTotal Expenses: Rs. " + str(total_expenses))
    file.write("\nRemaining Balance: Rs. " + str(remaining_balance))

print("\nExpenses saved successfully in expenses.txt!")
# View Saved Expense Report

view_report = input("\nDo you want to view your saved report? (yes/no): ")

if view_report.lower() == "yes":

    print("\n========== SAVED EXPENSE REPORT ==========")

    with open("expenses.txt", "r") as file:
        saved_data = file.read()
        print(saved_data)

print("\nThank you for using Student Expense Calculator!")
print("======================================")