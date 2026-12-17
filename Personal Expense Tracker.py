expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Search by Category")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        expenses.append({
            "category": category,
            "amount": amount
        })
        print("Expense added!")

    elif choice == "2":
        for i, expense in enumerate(expenses, start=1):
            print(i, expense["category"], expense["amount"])

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses)
        print("Total Spending: ₹", total)

    elif choice == "4":
        category = input("Enter category: ")
        found = False

        for expense in expenses:
            if expense["category"].lower() == category.lower():
                print(expense)
                found = True

        if not found:
            print("No expenses found!")

    elif choice == "5":
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            expenses.pop(number - 1)
            print("Expense deleted!")
        else:
            print("Invalid expense number!")

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
