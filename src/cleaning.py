import pandas as pd

def clean_data(input_path="data/raw_expenses.csv"):
    df = pd.read_csv(input_path)

    # Convert date
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Drop duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Standardize text
    df["Category"] = df["Category"].str.strip().str.title()
    df["Type"] = df["Type"].str.strip().str.title()

    # Feature engineering
    df["Month"] = df["Date"].dt.month_name()
    df["Weekday"] = df["Date"].dt.day_name()
    df["Day"] = df["Date"].dt.day

    # Save cleaned file
    df.to_csv("data/cleaned_expenses.csv", index=False)

    print("✅ Data cleaned and saved!")

if __name__ == "__main__":
    clean_data()