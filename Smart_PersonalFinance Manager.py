from datetime import datetime
import os
FILE_NAME = "finance_data.txt"
BUDGET_FILE = "budget.txt"
# Add income
def add_income():
        amount = float(input("Enter income amount: "))
        if amount <= 0:
            print("Enter a valid amount!")
            return
        source = input("Enter income source: ")
        date = datetime.now().strftime("%Y-%m-%d")
        with open(FILE_NAME, "a") as file:
            file.write(f"Income|{amount}|{source}|{date}\n")
        print("Income added successfully!")
# Add expense
def add_expense():
    #try:
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Enter a valid amount!")
            return
        category = input("Enter expense category: ")
        date = datetime.now().strftime("%Y-%m-%d")
        with open(FILE_NAME, "a") as file:
            file.write(f"Expense|{amount}|{category}|{date}\n")
        print("Expense added successfully!")
    #except ValueError:
        #print("Please enter a valid amount!")
# Read transactions
def read_transactions():
    transactions = []
    if not os.path.exists(FILE_NAME):
        return transactions
    with open(FILE_NAME, "r") as file:
        for line in file:
            try:
                parts = line.strip().split("|")
                if len(parts) == 4:
                    transactions.append({
                        "type": parts[0],
                        "amount": float(parts[1]),
                        "category": parts[2],
                        "date": parts[3]
                    })
            except ValueError:
                continue
    return transactions
# View transactions
def view_transactions():
    transactions = read_transactions()
    if not transactions:
        print("No transactions found!")
        return
    print("\n========== TRANSACTION HISTORY ==========")
    for i, item in enumerate(transactions, start=1):
        print("\nTransaction:", i)
        print("Type:", item["type"])
        print("Amount: Rs.", item["amount"])
        print("Category:", item["category"])
        print("Date:", item["date"])
# Financial summary
def financial_summary():
    transactions = read_transactions()
    income = 0
    expenses = 0
    for item in transactions:
        if item["type"] == "Income":
            income += item["amount"]
        elif item["type"] == "Expense":
            expenses += item["amount"]
    balance = income - expenses
    print("\n------------------------------ FINANCIAL SUMMARY ------------------------------")
    print("Total Income: Rs.", income)
    print("Total Expenses: Rs.", expenses)
    print("Remaining Balance: Rs.", balance)
    print("Savings: Rs.", max(0, balance))
# Set monthly budget
def set_budget():
        amount = float(input("Enter monthly budget: "))
        if amount <= 0:
            print("Enter a valid budget!")
            return
        with open(BUDGET_FILE, "w") as file:
            file.write(str(amount))
        print("Budget set successfully!")
# Check monthly budget
def check_budget():
    if not os.path.exists(BUDGET_FILE):
        print("Please set your budget first!")
        return
    try:
        with open(BUDGET_FILE, "r") as file:
            budget = float(file.read().strip())
        transactions = read_transactions()
        current_month = datetime.now().strftime("%Y-%m")
        expenses = 0
        for item in transactions:
            if (item["type"] == "Expense"
                    and item["date"].startswith(current_month)):
                expenses += item["amount"]
        remaining = budget - expenses
        print("\n---------------------------------BUDGET REPORT-----------------------------------")
        print("Monthly Budget: Rs.", budget)
        print("Total Expenses: Rs.", expenses)
        print("Remaining Budget: Rs.", remaining)
        if remaining < 0:
            print("Warning! Budget exceeded!")
        else:
            print("You are within your budget!")
    except ValueError:
        print("Budget file contains invalid data!")
# Category-wise report
def category_report():
    transactions = read_transactions()
    categories = {}
    for item in transactions:
        if item["type"] == "Expense":
            category = item["category"]
            categories[category] = (
                categories.get(category, 0) + item["amount"])
    if not categories:
        print("No expense records found!")
        return
    print("\n------------------------------------CATEGORY REPORT---------------------------------")
    for category, amount in categories.items():
        print(category, ":", amount)
# Monthly report
def monthly_report():
    month = input("Enter month (YYYY-MM): ")
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Enter month in YYYY-MM format!")
        return
    transactions = read_transactions()
    income = 0
    expenses = 0
    for item in transactions:
        if item["date"].startswith(month):
            if item["type"] == "Income":
                income += item["amount"]
            else:
                expenses += item["amount"]
    print("\n--------------------------------------MONTHLY REPORT-------------------------------------------")
    print("Month:", month)
    print("Income:", income)
    print("Expenses:", expenses)
    print("Balance:", income - expenses)
# Main menu
def main():
    while True:
        print("     SMART PERSONAL FINANCE MANAGER")
        print("----------------------------------------------------------------------------")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Financial Summary")
        print("5. Set Monthly Budget")
        print("6. Check Monthly Budget")
        print("7. Category-wise Report")
        print("8. Monthly Report")
        print("9. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            add_income()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            view_transactions()
        elif choice == "4":
            financial_summary()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            check_budget()
        elif choice == "7":
            category_report()
        elif choice == "8":
            monthly_report()
        elif choice == "9":
            print("Thank you for using Finance Manager!")
            break
        else:
            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()
