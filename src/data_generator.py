import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_expense_data(n=300):
    categories = ["Food", "Travel", "Rent", "Entertainment", "Bills", "Shopping"]
    types = ["Expense", "Income"]

    data = []
    start_date = datetime(2024, 1, 1)

    for i in range(n):
        date = start_date + timedelta(days=i)

        trans_type = random.choices(types, weights=[80, 20])[0]

        if trans_type == "Income":
            category = "Salary"
            amount = round(random.uniform(20000, 60000), 2)
        else:
            category = random.choice(categories)
            amount = round(random.uniform(100, 5000), 2)

        data.append([date, category, amount, trans_type])

    df = pd.DataFrame(data, columns=["Date", "Category", "Amount", "Type"])
    df.to_csv("data/raw_expenses.csv", index=False)
    print("✅ Synthetic dataset created successfully!")

if __name__ == "__main__":
    generate_expense_data()