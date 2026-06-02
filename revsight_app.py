import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="RevSight", page_icon="💳", layout="wide")
st.title("💳 RevSight — Personal Finance Analytics")
st.markdown("*Powered by 10,000 real-scale transactions · SQL · Python · Anomaly Detection*")

DB_PATH = "/Users/rashmithareddy/Desktop/revsight.db"

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

df = load_data()

st.sidebar.header("Filters")
categories = ["All"] + sorted(df['category'].unique().tolist())
selected_cat = st.sidebar.selectbox("Category", categories)
selected_type = st.sidebar.selectbox("Transaction Type", ["All", "debit", "credit"])
months = sorted(df['month'].unique().tolist())
selected_months = st.sidebar.select_slider("Month Range", options=months, value=(months[0], months[-1]))

filtered = df.copy()
if selected_cat != "All":
    filtered = filtered[filtered['category'] == selected_cat]
if selected_type != "All":
    filtered = filtered[filtered['type'] == selected_type]
filtered = filtered[(filtered['month'] >= selected_months[0]) & (filtered['month'] <= selected_months[1])]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Transactions", f"{len(filtered):,}")
col2.metric("Total Spend", f"£{filtered[filtered['type']=='debit']['amount'].sum():,.0f}")
col3.metric("Total Income", f"£{filtered[filtered['type']=='credit']['amount'].sum():,.0f}")
col4.metric("Avg Transaction", f"£{filtered['amount'].mean():,.2f}")

st.markdown("---")
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Spend by Category")
    cat_data = filtered[filtered['type']=='debit'].groupby('category')['amount'].sum().sort_values()
    fig1, ax1 = plt.subplots(figsize=(7, 4))
    ax1.barh(cat_data.index, cat_data.values, color='#4F46E5')
    ax1.set_xlabel("Amount (£)")
    st.pyplot(fig1)

with col_b:
    st.subheader("Monthly Spend Trend")
    monthly = filtered[filtered['type']=='debit'].groupby('month')['amount'].sum()
    fig2, ax2 = plt.subplots(figsize=(7, 4))
    ax2.plot(monthly.index, monthly.values, color='#4F46E5', marker='o', linewidth=2)
    ax2.axhline(monthly.mean(), color='red', linestyle='--', alpha=0.6, label='Average')
    ax2.tick_params(axis='x', rotation=90)
    ax2.legend()
    st.pyplot(fig2)

st.markdown("---")
st.subheader("Anomaly Detection — Unusual Spending Flagged")

anomalies = []
for category in df['category'].unique():
    cat_data = df[df['category']==category].groupby('month')['amount'].sum().reset_index()
    cat_data.columns = ['month', 'total_spent']
    mean = cat_data['total_spent'].mean()
    std = cat_data['total_spent'].std()
    if std > 0:
        cat_data['z_score'] = (cat_data['total_spent'] - mean) / std
        cat_data['category'] = category
        cat_data['is_anomaly'] = cat_data['z_score'].abs() > 1.5
        anomalies.append(cat_data)

anomaly_df = pd.concat(anomalies)
flagged = anomaly_df[anomaly_df['is_anomaly']].sort_values('z_score', ascending=False)
st.dataframe(flagged[['month','category','total_spent','z_score']].reset_index(drop=True), use_container_width=True)

st.markdown("---")
st.subheader("Transaction Log")
st.dataframe(filtered[['transaction_id','date','merchant','category','amount','type']].reset_index(drop=True), use_container_width=True)
