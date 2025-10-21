# monthly_report.py (updated)

# Ask user for input instead of fixed values
incomes = []
expenses = []

# Get 3 incomes and 3 expenses
print("Enter 3 income amounts:")
for i in range(3):
    amt = float(input(f"Income {i+1}: "))
    incomes.append(amt)

print("Enter 3 expense amounts:")
for i in range(3):
    amt = float(input(f"Expense {i+1}: "))
    expenses.append(amt)

total_income = sum(incomes)
total_expenses = sum(expenses)
balance = total_income - total_expenses

print("\n--- Monthly Summary ---")
print("Total Income:", total_income)
print("Total Expenses:", total_expenses)
print("Balance:", balance)
