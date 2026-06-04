import csv

FILE = "expenses.csv"

def add_expense():
    amount = input("Amount: ")
    category = input("Category: ")

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([amount, category])

    print("Expense Added")

def view_expenses():
    try:
        with open(FILE, "r") as f:
            for row in csv.reader(f):
                print(row)
    except FileNotFoundError:
        print("No expenses found")

while True:
    print("\n1.Add Expense")
    print("2.View Expenses")
    print("3.Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    else:
        break