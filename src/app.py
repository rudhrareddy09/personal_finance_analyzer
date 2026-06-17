import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sqlite3

DB_PATH = 'data/finance.db'

def query(sql):
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

# Page config
st.set_page_config(page_title="Personal Finance Analyzer", layout="wide")
st.title("Personal Finance Analyzer")

# Sidebar filters
st.sidebar.header("Filters")
categories = query("SELECT DISTINCT category FROM transactions ORDER BY category")
selected_cats = st.sidebar.multiselect("Categories", categories['category'].tolist(), default=categories['category'].tolist())

# Format for SQL
cat_filter = ",".join([f"'{c}'" for c in selected_cats])

# KPI row
col1, col2, col3, col4 = st.columns(4)

total_income = query(f"SELECT COALESCE(SUM(amount),0) as val FROM transactions WHERE amount > 0 AND category IN ({cat_filter})")
total_expenses = query(f"SELECT COALESCE(SUM(amount),0) as val FROM transactions WHERE amount < 0 AND category IN ({cat_filter})")
net = total_income['val'][0] + total_expenses['val'][0]
txn_count = query(f"SELECT COUNT(*) as val FROM transactions WHERE category IN ({cat_filter})")

col1.metric("Total Income", f"${total_income['val'][0]:,.2f}")
col2.metric("Total Expenses", f"${abs(total_expenses['val'][0]):,.2f}")
col3.metric("Net Savings", f"${net:,.2f}")
col4.metric("Transactions", f"{txn_count['val'][0]:,}")

# Monthly trend
st.subheader("Monthly Spending Trend")
monthly = query(f"""
    SELECT strftime('%Y-%m', date) as month,
           SUM(CASE WHEN amount > 0 THEN amount ELSE 0 END) as income,
           SUM(CASE WHEN amount < 0 THEN ABS(amount) ELSE 0 END) as expenses
    FROM transactions
    WHERE category IN ({cat_filter})
    GROUP BY month ORDER BY month
""")
fig_trend = go.Figure()
fig_trend.add_trace(go.Bar(x=monthly['month'], y=monthly['income'], name='Income', marker_color='green'))
fig_trend.add_trace(go.Bar(x=monthly['month'], y=monthly['expenses'], name='Expenses', marker_color='red'))
fig_trend.update_layout(barmode='group', height=400)
st.plotly_chart(fig_trend, use_container_width=True)

# Category breakdown
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Spending by Category")
    by_cat = query(f"""
        SELECT category, ABS(SUM(amount)) as total
        FROM transactions
        WHERE amount < 0 AND category IN ({cat_filter})
        GROUP BY category ORDER BY total DESC
    """)
    fig_pie = px.pie(by_cat, values='total', names='category', hole=0.4)
    st.plotly_chart(fig_pie, use_container_width=True)

with col_right:
    st.subheader("Top 10 Largest Expenses")
    top_expenses = query(f"""
        SELECT date, description, amount, category
        FROM transactions
        WHERE amount < 0 AND category IN ({cat_filter})
        ORDER BY amount ASC LIMIT 10
    """)
    st.dataframe(top_expenses, use_container_width=True)

# Monthly category heatmap
st.subheader("Monthly Spending by Category")
heatmap_data = query(f"""
    SELECT strftime('%Y-%m', date) as month, category, ABS(SUM(amount)) as total
    FROM transactions
    WHERE amount < 0 AND category IN ({cat_filter})
    GROUP BY month, category
""")
pivot = heatmap_data.pivot(index='category', columns='month', values='total').fillna(0)
fig_heat = px.imshow(pivot, aspect='auto', color_continuous_scale='Reds')
st.plotly_chart(fig_heat, use_container_width=True)

# Raw data
with st.expander("View Raw Transactions"):
    raw = query(f"SELECT * FROM transactions WHERE category IN ({cat_filter}) ORDER BY date DESC LIMIT 100")
    st.dataframe(raw, use_container_width=True)