# 💰 Expense Tracker

A Python-based data analysis project that reads daily expense data
from a CSV file, calculates spending statistics, generates visual
charts, and saves a monthly summary report automatically.

---

## 📌 What This Project Does

- Reads expense data from a CSV file
- Cleans and prepares the data using Pandas
- Calculates total spending, daily average, and category-wise breakdown
- Generates a bar chart and pie chart using Matplotlib
- Saves charts as image files and a text report to the outputs folder

---

## 🛠️ Libraries Used

| Library    | Purpose                       |
| ---------- | ----------------------------- |
| Pandas     | Load, clean, and analyse data |
| NumPy      | Calculate averages and stats  |
| Matplotlib | Create and save charts        |
| os         | Create output folders         |
| datetime   | Add date to the report        |

---

## 📁 Project Structure

expense_tracker/
├── data/
│ └── expenses.csv ← Your expense data file
├── outputs/
│ ├── charts/
│ │ ├── category_bar.png ← Bar chart saved here
│ │ └── expense_pie.png ← Pie chart saved here
│ └── reports/
│ └── expense_report.txt ← Text report saved here
├── main.py ← Run this file
└── README.md ← You are reading this

---

## 📊 Input File Format

Your expenses.csv file must have these four columns:

Date,Category,Description,Amount
2024-01-01,Food,Lunch at canteen,150
2024-01-02,Travel,Bus fare,50
2024-01-03,Shopping,New T-shirt,800

Supported Categories:

- Food
- Travel
- Shopping
- Entertainment
- Health
- Education

---

## ▶️ How to Run

Step 1 — Install required libraries
pip install pandas numpy matplotlib

Step 2 — Place your expenses.csv file inside the data/ folder

Step 3 — Run the project
python main.py

Step 4 — Check the outputs/ folder for charts and report

---

## 📤 Output

After running main.py you will get:

1. outputs/charts/category_bar.png
   → Bar chart showing spending per category

2. outputs/charts/expense_pie.png
   → Pie chart showing expense share by category

3. outputs/reports/expense_report.txt
   → Text report with total spending, daily average,
   top category, and full category breakdown

---

## 📋 Sample Report Output

========================================
MONTHLY EXPENSE REPORT
Generated: 2024-12-31
========================================

Total Spent : ₹45230
Daily Average : ₹185.37
Highest Expense : ₹3500 (Diwali clothes)
Top Category : Shopping

## Category Breakdown:

Shopping : ₹18200
Food : ₹12400
Entertainment : ₹6800
Health : ₹4200
Education : ₹2800
Travel : ₹830

---

## 💡 Ideas to Extend This Project

- Add monthly budget limits and flag overspending
- Filter expenses by month or date range
- Add a line chart for daily spending trends
- Allow user to add new expenses from keyboard input
- Export the report as a PDF

---

## 🎯 Skills Demonstrated

- CSV file handling with Pandas
- Data cleaning and missing value handling
- GroupBy operations and aggregations
- Bar chart and pie chart with Matplotlib
- Writing and saving text reports
- Professional project folder structure

---

## 👨‍💻 Author

Built as part of the Python + AI/ML Book
Chapter 16 — Capstone Projects
