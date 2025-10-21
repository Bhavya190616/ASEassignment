# monthly_report.py

# This program calculates total income and expenses for the month
# and gives a simple monthly summary.

income = [2000, 1500, 3000]  # Example incomes
expenses = [1200, 800, 600]  # Example expenses

# Calculate totals
total_income = sum(income)
total_expenses = sum(expenses)
balance = total_income - total_expenses

# Display results
print("Total Income:", total_income)
print("Total Expenses:", total_expenses)
print("Monthly Balance:", balance)
