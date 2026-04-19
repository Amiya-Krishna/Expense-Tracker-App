import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Expense Tracker", layout="wide")

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/cleaned_expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])

# ---------------- CLEAN UI ----------------
st.markdown("""
    <style>
    .title {
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        color: #00C897;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="title">💳 Smart Expense Tracker Dashboard</p>', unsafe_allow_html=True)

st.markdown("---")

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.title("💰 Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    df["Category"].unique()
)

type_filter = st.sidebar.radio(
    "Transaction Type",
    ["All", "Expense", "Income"]
)

# ---------------- FILTER DATA ----------------
filtered = df[df["Category"].isin(category_filter)].copy()

if type_filter != "All":
    filtered = filtered[filtered["Type"] == type_filter]

# ---------------- KPIs (FIXED LOGIC) ----------------
income = filtered[filtered["Type"] == "Income"]["Amount"].sum()
expense = filtered[filtered["Type"] == "Expense"]["Amount"].sum()
savings = income - expense

if income > 0:
    savings_rate = (savings / income) * 100
else:
    savings_rate = 0

# ---------------- KPI DISPLAY ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Income", f"₹ {income:,.0f}")
col2.metric("💸 Expenses", f"₹ {expense:,.0f}")
col3.metric("🏦 Savings", f"₹ {savings:,.0f}")
col4.metric("📊 Savings Rate", f"{savings_rate:.2f}%")

st.markdown("---")

# ---------------- CATEGORY CHART ----------------
st.subheader("📊 Category-wise Spending")

expense_data = filtered[filtered["Type"] == "Expense"].groupby("Category")["Amount"].sum()

if expense_data.sum() == 0:
    st.warning("No expense data available for selected filters.")
else:
    fig1, ax1 = plt.subplots()
    ax1.pie(expense_data, labels=expense_data.index, autopct="%1.1f%%", startangle=90)
    ax1.axis("equal")
    st.pyplot(fig1)

# ---------------- MONTHLY TREND ----------------
st.subheader("📈 Monthly Expense Trend")

temp = filtered.copy()
temp["Month"] = temp["Date"].dt.month

monthly = temp[temp["Type"] == "Expense"].groupby("Month")["Amount"].sum()

fig2, ax2 = plt.subplots()
ax2.plot(monthly.index, monthly.values, marker="o", color="#00C897")
ax2.set_title("Monthly Expenses")
ax2.set_xlabel("Month")
ax2.set_ylabel("Amount")
ax2.grid(True)

st.pyplot(fig2)

# ---------------- RAW DATA ----------------
st.subheader("📄 Transaction Data")

st.dataframe(filtered, use_container_width=True)