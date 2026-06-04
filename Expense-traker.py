## Expense Tracker Project

expenses = []

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            amount = float(input("Enter expense amount: ₹"))
            expenses.append(amount)
            print("✅ Expense added successfully!")
        except ValueError:
            print("❌ Please enter a valid number!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded yet.")
        else:
            print("\n----- Expenses List -----")
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. ₹{expense}")

    elif choice == "3":
        total = sum(expenses)
        print(f"\n💰 Total Spent: ₹{total}")

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("❌ Invalid choice! Please select 1, 2, 3, or 4.") Expense-traker.py

