import streamlit as st
import pandas as pd
from src.data_processing import *

# ======================
# PAGE CONFIG
# ======================
st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Expense Tracker Dashboard")

# ======================
# LOAD DATA
# ======================
file_path = "data/Personal_Finance_Dataset.csv"
df = load_and_clean_data(file_path)

# ======================
# SIDEBAR FILTERS
# ======================
st.sidebar.header("🔍 Filters")

# Date filter
min_date = df['Date'].min()
max_date = df['Date'].max()

date_range = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date]
)

# Category filter
category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Payment filter
if 'Payment Method' in df.columns:
    payment_filter = st.sidebar.multiselect(
        "Select Payment Method",
        options=df['Payment Method'].unique(),
        default=df['Payment Method'].unique()
    )
else:
    payment_filter = []

# ======================
# APPLY FILTERS
# ======================
df_filtered = df.copy()

# Date filter
if len(date_range) == 2:
    df_filtered = df_filtered[
        (df_filtered['Date'] >= pd.to_datetime(date_range[0])) &
        (df_filtered['Date'] <= pd.to_datetime(date_range[1]))
    ]

# Category filter
df_filtered = df_filtered[df_filtered['Category'].isin(category_filter)]

# Payment filter
if payment_filter:
    df_filtered = df_filtered[df_filtered['Payment Method'].isin(payment_filter)]

# ======================
# KPI METRICS
# ======================
total_expense, total_transactions = get_summary(df_filtered)
avg_expense = df_filtered['Amount'].mean()

st.subheader("📊 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Expense", f"₹ {total_expense:,.2f}")
col2.metric("Transactions", total_transactions)
col3.metric("Avg Expense", f"₹ {avg_expense:,.2f}")

# ======================
# CHARTS (ONE PAGE GRID)
# ======================
st.subheader("📈 Analysis Dashboard")

col1, col2 = st.columns(2)

# Category chart
with col1:
    st.markdown("### 📂 Category-wise Spending")
    cat_data = category_analysis(df_filtered)
    st.bar_chart(cat_data)

# Monthly chart
with col2:
    st.markdown("### 📅 Monthly Trend")
    monthly_data = monthly_analysis(df_filtered)
    st.line_chart(monthly_data)

# ======================
# SECOND ROW CHARTS
# ======================
col3, col4 = st.columns(2)

# Payment chart
with col3:
    if 'Payment Method' in df.columns:
        st.markdown("### 💳 Payment Method")
        payment_data = payment_analysis(df_filtered)
        st.bar_chart(payment_data)

# Daily trend
with col4:
    st.markdown("### 📆 Day-wise Spending")
    day_data = df_filtered.groupby('Day')['Amount'].sum()
    st.bar_chart(day_data)

# ======================
# INSIGHTS
# ======================
st.subheader("🧠 Insights")

insights = generate_insights(df_filtered)

for ins in insights:
    st.write(f"• {ins}")

# ======================
# DATA TABLE
# ======================
st.subheader("📄 Transaction Data")

st.dataframe(df_filtered, use_container_width=True)

# ======================
# DOWNLOAD BUTTON
# ======================
csv = df_filtered.to_csv(index=False).encode('utf-8')

st.download_button(
    label="⬇ Download Filtered Data",
    data=csv,
    file_name='filtered_expenses.csv',
    mime='text/csv',
)