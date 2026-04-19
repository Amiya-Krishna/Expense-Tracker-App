import pandas as pd

def run_analysis():
    df = pd.read_csv("data/cleaned_expenses.csv")
    df["Date"] = pd.to_datetime(df["Date"])

    expense_df = df[df["Type"] == "Expense"]

    print("\n📊 CATEGORY WISE SPENDING")
    print(expense_df.groupby("Category")["Amount"].sum().sort_values(ascending=False))

    print("\n📅 MONTHLY SPENDING")
    print(expense_df.groupby("Month")["Amount"].sum())

    print("\n💰 INCOME VS EXPENSE")
    print(df.groupby("Type")["Amount"].sum())

    print("\n⚠️ TOP SPENDING CATEGORY")
    print(expense_df.groupby("Category")["Amount"].sum().idxmax())

if __name__ == "__main__":
    run_analysis()