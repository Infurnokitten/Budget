def budget_planner():
    print("Simple Budget Planner")

    # Get income
    income = float(input("Enter you total monthly income: $"))

    # Get categories
    categories = {}
    while True:
        category = input("\nEnter an expense category (or type 'done' to finish): ")
        if category.lower() == "done":
            break
        amount = float(input(f"How much do you want to allocate to {category}? $"))
        categories[category] = amount
    
    # Calculate totals
    total_expenses = sum(categories.values())
    remaining = income - total_expenses
    
    # Display results
    print("\n📊 Budget Summary 📊")
    print(f"Total Income: ${income:.2f}")
    for cat, amt in categories.items():
        print(f"  {cat}: ${amt:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Balance: ${remaining:.2f}")
    
    if remaining < 0:
        print("⚠️ Warning: You are overspending!")
    else:
        print("✅ Your budget looks good!")

# Run program
budget_planner()