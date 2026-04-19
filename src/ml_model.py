import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/cleaned_expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Only expenses
df = df[df["Type"] == "Expense"]

# Feature: Month number
df["Month"] = df["Date"].dt.month

# Aggregate monthly spending
monthly = df.groupby("Month")["Amount"].sum().reset_index()

X = monthly[["Month"]]
y = monthly["Amount"]

# ---------------- TRAIN MODEL ----------------
model = LinearRegression()
model.fit(X, y)

# ---------------- PREDICT NEXT MONTH ----------------
next_month = [[13]]  # simple extrapolation
prediction = model.predict(next_month)

print(f"📊 Predicted Expense for Next Month: ₹{prediction[0]:.2f}")