import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt
from collections import defaultdict

FILE_NAME = "expenses.csv"

def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date == "":
        date = datetime.today().strftime('%Y-%m-%d')

    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount")
        return

    description = input("Enter description: ")

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added!")

def read_expenses():
    expenses = []
    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["Amount"] = float(row["Amount"])
            expenses.append(row)
    return expenses

def monthly_summary():
    expenses = read_expenses()
    month = input("Enter month (MM): ")
    year = input("Enter year (YYYY): ")

    total = 0
    for exp in expenses:
        exp_date = datetime.strptime(exp["Date"], "%Y-%m-%d")
        if exp_date.month == int(month) and exp_date.year == int(year):
            total += exp["Amount"]

    print(f"Total: ₹{total:.2f}")

def category_breakdown():
    expenses = read_expenses()
    category_totals = defaultdict(float)

    for exp in expenses:
        category_totals[exp["Category"]] += exp["Amount"]

    for cat, amt in category_totals.items():
        print(f"{cat}: ₹{amt:.2f}")

    return category_totals

def plot_pie_chart():
    data = category_breakdown()
    labels = list(data.keys())
    sizes = list(data.values())

    if not sizes:
        print("No data")
        return

    plt.figure()
    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.show()

def highest_spending_category():
    data = category_breakdown()
    if not data:
        return
    highest = max(data, key=data.get)
    print(f"Highest: {highest}")

def menu():
    initialize_file()
    while True:
        print("\n1.Add 2.Summary 3.Breakdown 4.Chart 5.Highest 6.Exit")
        choice = input("Choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            monthly_summary()
        elif choice == '3':
            category_breakdown()
        elif choice == '4':
            plot_pie_chart()
        elif choice == '5':
            highest_spending_category()
        elif choice == '6':
            break
