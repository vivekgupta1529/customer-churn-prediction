expensesList = []

print("Welcome to Expense Tracker : ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = input("Please Enter Your Choice : ")

    if not choice.isdigit():
        print("Please enter a valid number")
        continue

    choice = int(choice)

    # ADD Expense
    if choice == 1:
        date = input("Date of Expense?: ")
        category = input("What type of expense is it? (Food, Travel, Makeup, Books): ")
        description = input("Any additional details?: ")
        amount = float(input("Enter the amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)
        print("\nDONE. Expense is added successfully")

    # VIEW ALL EXPENSES
    elif choice == 2:
        if len(expensesList) == 0:
            print("No Expenses Added. Go do some expenses.")
        else:
            print("===== Ye apka sara expense ======")
            count = 1
            for eachKharcha in expensesList:
                print(f"Kharcha Number {count} -> {eachKharcha['date']}, {eachKharcha['category']}, {eachKharcha['description']}, {eachKharcha['amount']}")
                count += 1

    # TOTAL EXPENSES
    elif choice == 3:
        total = 0
        for eachKrcha in expensesList:
            total += eachKrcha["amount"]

        print("\nTOTAL Expenses =", total)

    # EXIT
    elif choice == 4:
        print("Thank you for using our System.")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")