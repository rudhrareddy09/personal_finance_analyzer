# Personal Finance Analyzer

Interactive Streamlit dashboard for analyzing personal spending patterns, built on a SQL data warehouse (SQLite) with automated transaction categorization and visual analytics.

## Features
- KPI summary (income, expenses, net savings)
- Monthly income vs expense trend charts
- Category-based spending breakdown (donut chart)
- Top 10 largest expenses
- Monthly spending heatmap by category
- Filterable by spending category
- Expandable raw transaction viewer

## Key Insights (from 2,000 synthetic transactions)
- Total Income: $834,209 | Total Expenses: $447,080
- Net Savings: $387,130
- Rent accounts for 74% of all spending
- Subscriptions are the smallest expense category

## Tech Stack
Python, Streamlit, Plotly, SQLite, pandas, SQL

## Setup
\`\`\`bash
pip install -r requirements.txt
python3 src/generate_data.py
python3 src/database.py
streamlit run src/app.py
\`\`\`

## Screenshots
Dashboard provides monthly trends, category breakdowns, and spending heatmaps.