import os

print("🚀 Starting Expense Tracker Pipeline...")

os.system("python src/data_generator.py")
os.system("python src/cleaning.py")
os.system("python src/analysis.py")

print("✅ Pipeline Completed!")
print("Run dashboard using: streamlit run dashboard/app.py")