Smart Expense Tracker with Insights


Problem Statement

Many individuals struggle to track daily expenses and understand their spending patterns. This project provides a Python-based solution to log, categorize, and analyze expenses efficiently.


Objectives
Record daily expenses including date, category, amount, and description
Categorize spending (Food, Travel, Bills, Shopping, etc.)
Generate monthly summaries and meaningful insights



Key Features
🖥️ CLI-based user interface (simple and interactive)
💾 Data storage using JSON (lightweight and easy to manage)
📅 Monthly expense summary (filtered by month and year)
📊 Category-wise breakdown with pie chart visualization
🔍 Detection of highest spending category
⚠️ Smart insights for overspending detection



How It Works
User adds daily expenses with details
Data is stored in a JSON file
Monthly filtering is applied based on user input
Expenses are aggregated:
Total monthly spend
Category-wise totals
Highest spending category is identified
A pie chart is generated to visualize spending distribution
Insights are generated based on spending patterns


Technologies Used
Python (Core Programming)
JSON (Data Storage)
Matplotlib (Data Visualization)


How to Run
Clone or download the project
Open the project folder in VS Code

Install required library:
pip install matplotlib

Run the application:
python main.py


Sample Output
Total monthly expenses
Category-wise spending
Highest spending category
Visual pie chart of expenses
Insight message (e.g., overspending alert)


![alt text](<adding expense.png>) ![alt text](<pie chart.png>) ![alt text](results.png) ![alt text](breakdown.png)
