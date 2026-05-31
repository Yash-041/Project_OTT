# main.py — Expense Tracker
# Run this file to execute the full project

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import datetime
import os

# ── Setup ─────────────────────────────────────
os.makedirs("outputs/charts", exist_ok=True)
os.makedirs("outputs/reports", exist_ok=True)

# ── Load ──────────────────────────────────────
df = pd.read_csv("data/expenses.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Amount"] = df["Amount"].fillna(0)
df["Category"] = df["Category"].fillna("Other")

# ── Analyse ───────────────────────────────────
total_spent = df["Amount"].sum()
daily_avg = np.mean(df["Amount"])
max_expense = df["Amount"].max()
max_row = df[df["Amount"] == max_expense].iloc[0]
category_totals = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
top_category = category_totals.idxmax()

# ── Charts ────────────────────────────────────
# Bar Chart
plt.figure(figsize=(8, 5))
category_totals.plot(kind="bar", color="steelblue", edgecolor="black")
plt.title("Monthly Spending by Category")
plt.xlabel("Category")
plt.ylabel("Amount (₹)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/charts/category_bar.png")
plt.close()

# Pie Chart
plt.figure(figsize=(6, 6))
category_totals.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Expense Share by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig("outputs/charts/expense_pie.png")
plt.close()

# ── Report ────────────────────────────────────
with open("outputs/reports/expense_report.txt", "w", encoding="utf-8") as f:
    f.write("=" * 45 + "\n")
    f.write("       MONTHLY EXPENSE REPORT\n")
    f.write(f"       Generated: {datetime.date.today()}\n")
    f.write("=" * 45 + "\n\n")
    f.write(f"Total Spent      : ₹{total_spent}\n")
    f.write(f"Daily Average    : ₹{daily_avg:.2f}\n")
    f.write(f"Highest Expense  : ₹{max_expense} ({max_row['Description']})\n")
    f.write(f"Top Category     : {top_category}\n\n")
    f.write("Category Breakdown:\n")
    f.write("-" * 30 + "\n")
    for category, amount in category_totals.items():
        f.write(f"  {category:<15} : ₹{amount}\n")

print("Expense Tracker complete. Check the outputs/ folder.")



