import csv
from datetime import datetime

def log_transaction(type, amount, category):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('ledger.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, type, amount, category])
    print(f"Successfully added {type}: ${amount}")

def show_balance():
    total = 0.0
    try:
        with open('ledger.csv', mode='r') as file:
            reader = csv.reader(file)
            for row in reader:
                amount = float(row[2])
                if row[1] == "Income":
                    total += amount
                else:
                    total -= amount
        print(f"\n--- Current Balance: ${total:.2f} ---")
    except FileNotFoundError:
        print("\nNo transactions found. Balance is $0.00")

def main():
    while True:
        print("\n1. Add Income\n2. Add Expense\n3. Check Balance\n4. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            amt = input("Enter income amount: ")
            cat = input("Category (e.g., Sales, Refund): ")
            log_transaction("Income", amt, cat)
        elif choice == '2':
            amt = input("Enter expense amount: ")
            cat = input("Category (e.g., Shipping, Inventory): ")
            log_transaction("Expense", amt, cat)
        elif choice == '3':
            show_balance()
        elif choice == '4':
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()