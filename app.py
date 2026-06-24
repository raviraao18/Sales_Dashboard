import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load Data
df = pd.read_csv("Sales_data.csv")

# Convert Date Column
df["Date"] = pd.to_datetime(df["Date"])

# Sidebar Filters
st.sidebar.header("Filters")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

selected_category = st.sidebar.multiselect(
    "Select Product Category",
    options=df["Product_Category"].unique(),
    default=df["Product_Category"].unique()
)

# Filter Data
filtered_df = df[
    (df["Region"].isin(selected_region)) &
    (df["Product_Category"].isin(selected_category))
]

# Dashboard Title
st.title("📊 Sales Performance Dashboard")
st.markdown("---")

# KPI Cards
total_revenue = filtered_df["Total_Revenue"].sum()
total_units = filtered_df["Units_Sold"].sum()
total_transactions = filtered_df["Transaction_ID"].nunique()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Total Revenue", f"${total_revenue:,.2f}")

with col2:
    st.metric("📦 Units Sold", f"{total_units:,}")

with col3:
    st.metric("🧾 Transactions", f"{total_transactions:,}")

st.markdown("---")

# Revenue by Product Category
category_revenue = (
    filtered_df.groupby("Product_Category")["Total_Revenue"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    category_revenue,
    x="Product_Category",
    y="Total_Revenue",
    title="Revenue by Product Category",
    text_auto=".2s"
)

st.plotly_chart(fig1, use_container_width=True)

# Two Charts Side by Side
col1, col2 = st.columns(2)

with col1:
    region_revenue = (
        filtered_df.groupby("Region")["Total_Revenue"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        region_revenue,
        names="Region",
        values="Total_Revenue",
        title="Revenue by Region"
    )

    st.plotly_chart(fig2, use_container_width=True)

with col2:
    payment_data = (
        filtered_df["Payment_Method"]
        .value_counts()
        .reset_index()
    )

    payment_data.columns = ["Payment_Method", "Count"]

    fig3 = px.pie(
        payment_data,
        names="Payment_Method",
        values="Count",
        title="Payment Method Distribution"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Monthly Revenue Trend
monthly_revenue = (
    filtered_df.groupby(
        filtered_df["Date"].dt.to_period("M")
    )["Total_Revenue"]
    .sum()
    .reset_index()
)

monthly_revenue["Date"] = monthly_revenue["Date"].astype(str)

fig4 = px.line(
    monthly_revenue,
    x="Date",
    y="Total_Revenue",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(fig4, use_container_width=True)

# Top 10 Products
top_products = (
    filtered_df.groupby("Product_Name")["Total_Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig5 = px.bar(
    top_products,
    x="Product_Name",
    y="Total_Revenue",
    title="Top 10 Products by Revenue",
    text_auto=".2s"
)

st.plotly_chart(fig5, use_container_width=True)

# Dataset Preview
with st.expander("View Dataset"):
    st.dataframe(filtered_df)