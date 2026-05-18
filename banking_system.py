# banking_system.py — Nirloba IT Pvt Ltd Internship Project
# Author: Intern
# Core Python concepts: loops, dictionaries, functions, conditional statements

accounts = {}
acc_counter = 1001


def create_account(name, initial_deposit=0):
    """Create a new bank account."""
    global acc_counter
    if initial_deposit < 0:
        return "Error: Initial deposit cannot be negative."
    acc_id = f"ACC{acc_counter}"
    accounts[acc_id] = {
        "name": name,
        "balance": initial_deposit,
        "transactions": []
    }
    if initial_deposit > 0:
        accounts[acc_id]["transactions"].append(
            {"type": "Opening deposit", "amount": initial_deposit}
        )
    acc_counter += 1
    return f"Account {acc_id} created successfully for {name}."


def deposit(acc_id, amount):
    """Deposit money into an account."""
    if acc_id not in accounts:
        return "Error: Account not found."
    if amount <= 0:
        return "Error: Deposit amount must be positive."
    accounts[acc_id]["balance"] += amount
    accounts[acc_id]["transactions"].append(
        {"type": "Deposit", "amount": amount}
    )
    bal = accounts[acc_id]["balance"]
    return f"Deposited Rs.{amount:.2f}. New balance: Rs.{bal:.2f}"


def withdraw(acc_id, amount):
    """Withdraw money from an account."""
    if acc_id not in accounts:
        return "Error: Account not found."
    if amount <= 0:
        return "Error: Withdrawal amount must be positive."
    if amount > accounts[acc_id]["balance"]:
        return "Error: Insufficient balance."
    accounts[acc_id]["balance"] -= amount
    accounts[acc_id]["transactions"].append(
        {"type": "Withdrawal", "amount": -amount}
    )
    bal = accounts[acc_id]["balance"]
    return f"Withdrawn Rs.{amount:.2f}. New balance: Rs.{bal:.2f}"


def check_balance(acc_id):
    """Return current balance for an account."""
    if acc_id not in accounts:
        return "Error: Account not found."
    name = accounts[acc_id]["name"]
    bal = accounts[acc_id]["balance"]
    return f"Account holder: {name} | Balance: Rs.{bal:.2f}"


def view_transactions(acc_id):
    """Print all transactions for an account."""
    if acc_id not in accounts:
        return "Error: Account not found."
    txns = accounts[acc_id]["transactions"]
    if not txns:
        return "No transactions found."
    print(f"\n--- Transaction History for {acc_id} ---")
    for i, t in enumerate(txns, 1):
        sign = "+" if t["amount"] >= 0 else ""
        print(f"  {i}. {t['type']}: {sign}Rs.{t['amount']:.2f}")
    return ""


def main():
    print("=" * 40)
    print("   Simple Banking System")
    print("   Nirloba IT Pvt Ltd Internship")
    print("=" * 40)

    while True:
        print("\n--- Main Menu ---")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Balance Inquiry")
        print("5. View Transactions")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == "1":
            name = input("Enter account holder name: ").strip()
            try:
                dep = float(input("Enter initial deposit amount (Rs.): "))
                print(create_account(name, dep))
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "2":
            acc_id = input("Enter Account ID (e.g. ACC1001): ").strip().upper()
            try:
                amt = float(input("Enter deposit amount (Rs.): "))
                print(deposit(acc_id, amt))
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "3":
            acc_id = input("Enter Account ID (e.g. ACC1001): ").strip().upper()
            try:
                amt = float(input("Enter withdrawal amount (Rs.): "))
                print(withdraw(acc_id, amt))
            except ValueError:
                print("Error: Please enter a valid number.")

        elif choice == "4":
            acc_id = input("Enter Account ID (e.g. ACC1001): ").strip().upper()
            print(check_balance(acc_id))

        elif choice == "5":
            acc_id = input("Enter Account ID (e.g. ACC1001): ").strip().upper()
            result = view_transactions(acc_id)
            if result:
                print(result)

        elif choice == "6":
            print("\nThank you for banking with us. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
