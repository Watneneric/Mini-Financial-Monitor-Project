# Personal Finance Tracker for a UCU University Student
#WATNEN ERIC OYWAK M23B23/040
#BSCS

# Step 1: Initialize budget
budget = float(input("Enter your budget for the week: "))

while budget < 0:
    print("Budget cannot be negative.")
    budget = float(input("Enter your budget again: "))

# Lists to store transactions
transactions = []
total_expenses = 0

print("\nEnter at least 5 transactions.")

# Step 2: Transaction logging
for i in range(5):
    description = input(f"\nEnter description for transaction {i+1}: ")
    amount = float(input("Enter amount spent: "))

    transactions.append((description, amount))
    total_expenses += amount

    # Step 3: Real-time fiscal oversight
    if total_expenses > budget:
        print("You have exceeded your budget!")

# Option to add more transactions
while True:
    more = input("\nDo you want to add another transaction? (yes/no): ").lower()
    if more == "no":
        break

    description = input("Enter description: ")
    amount = float(input("Enter amount spent: "))

    transactions.append((description, amount))
    total_expenses += amount

    if total_expenses > budget:
        print("⚠ WARNING: You have exceeded your budget!")

# Step 4: Final financial summary
print("\n----- FINANCIAL SUMMARY -----")
print(f"Initial Budget: {budget}")
print(f"Total Expenses: {total_expenses}")

balance = budget - total_expenses

if balance >= 0:
    print(f"Remaining Balance: {balance}")
else:
    print(f"Deficit: {-balance}")

print("\nTransaction Log:")
for desc, amt in transactions:
    print(f"- {desc}: {amt}")