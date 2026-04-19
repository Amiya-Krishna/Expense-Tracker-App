import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def visualize():
    df = pd.read_csv("data/cleaned_expenses.csv")
    expense_df = df[df["Type"] == "Expense"]

    sns.set(style="whitegrid")

    # Category spending
    plt.figure(figsize=(10,5))
    category = expense_df.groupby("Category")["Amount"].sum()
    sns.barplot(x=category.index, y=category.values, palette="viridis")
    plt.title("Category-wise Spending")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # Pie chart
    plt.figure(figsize=(6,6))
    plt.pie(category, labels=category.index, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

    # Monthly trend
    df["Date"] = pd.to_datetime(df["Date"])
    df["MonthNum"] = df["Date"].dt.month

    monthly = expense_df.groupby(df["MonthNum"])["Amount"].sum()

    plt.figure(figsize=(8,4))
    plt.plot(monthly.index, monthly.values, marker="o")
    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    visualize()