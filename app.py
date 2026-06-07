import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")

# -------------------------------
# DATA IMPORT
# -------------------------------

source = st.sidebar.selectbox(
    "Select Data Source",
    ["CSV", "Excel", "Database"]
)

df = None

if source == "CSV":
    file = st.sidebar.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if file:
        df = pd.read_csv(file)

elif source == "Excel":
    file = st.sidebar.file_uploader(
        "Upload Excel",
        type=["xlsx"]
    )

    if file:
        df = pd.read_excel(file)

elif source == "Database":

    host = st.sidebar.text_input("Host")
    user = st.sidebar.text_input("User")
    password = st.sidebar.text_input(
        "Password",
        type="password"
    )
    db = st.sidebar.text_input("Database")

    if st.sidebar.button("Connect"):
        engine = create_engine(
            f"mysql+pymysql://{user}:{password}@{host}/{db}"
        )

        query = "SELECT * FROM sales"
        df = pd.read_sql(query, engine)

# -------------------------------
# PROCESS DATA
# -------------------------------

if df is not None:

    df["Date"] = pd.to_datetime(df["Date"])
    df["Revenue"] = df["Quantity"] * df["Price"]

    # ---------------------------
    # FILTERS
    # ---------------------------

    st.sidebar.header("Filters")

    region_filter = st.sidebar.multiselect(
        "Region",
        df["Region"].unique(),
        default=df["Region"].unique()
    )

    product_filter = st.sidebar.multiselect(
        "Product",
        df["Product"].unique(),
        default=df["Product"].unique()
    )

    start_date = st.sidebar.date_input(
        "Start Date",
        df["Date"].min()
    )

    end_date = st.sidebar.date_input(
        "End Date",
        df["Date"].max()
    )

    filtered_df = df[
        (df["Region"].isin(region_filter))
        & (df["Product"].isin(product_filter))
        & (df["Date"] >= pd.to_datetime(start_date))
        & (df["Date"] <= pd.to_datetime(end_date))
    ]

    # ---------------------------
    # KPI CARDS
    # ---------------------------

    total_sales = filtered_df["Quantity"].sum()
    total_revenue = filtered_df["Revenue"].sum()
    total_orders = filtered_df["OrderID"].nunique()

    avg_order_value = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Sales",
        f"{total_sales:,}"
    )

    col2.metric(
        "Total Revenue",
        f"${total_revenue:,.2f}"
    )

    col3.metric(
        "Orders",
        total_orders
    )

    col4.metric(
        "Avg Order Value",
        f"${avg_order_value:,.2f}"
    )

    st.divider()

    # ---------------------------
    # REVENUE TREND
    # ---------------------------

    revenue_trend = (
        filtered_df
        .groupby("Date")["Revenue"]
        .sum()
        .reset_index()
    )

    fig_trend = px.line(
        revenue_trend,
        x="Date",
        y="Revenue",
        title="Revenue Trend"
    )

    st.plotly_chart(
        fig_trend,
        use_container_width=True
    )

    # ---------------------------
    # TOP PRODUCTS
    # ---------------------------

    col1, col2 = st.columns(2)

    top_products = (
        filtered_df
        .groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_products = px.bar(
        top_products,
        x="Product",
        y="Revenue",
        title="Top Products by Revenue"
    )

    col1.plotly_chart(
        fig_products,
        use_container_width=True
    )

    # ---------------------------
    # REGION PERFORMANCE
    # ---------------------------

    region_sales = (
        filtered_df
        .groupby("Region")["Revenue"]
        .sum()
        .reset_index()
    )

    fig_region = px.pie(
        region_sales,
        names="Region",
        values="Revenue",
        title="Revenue by Region"
    )

    col2.plotly_chart(
        fig_region,
        use_container_width=True
    )

    # ---------------------------
    # MONTHLY SALES
    # ---------------------------

    filtered_df["Month"] = (
        filtered_df["Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_sales = (
        filtered_df
        .groupby("Month")["Revenue"]
        .sum()
        .reset_index()
    )

    fig_month = px.bar(
        monthly_sales,
        x="Month",
        y="Revenue",
        title="Monthly Revenue"
    )

    st.plotly_chart(
        fig_month,
        use_container_width=True
    )

    # ---------------------------
    # DATA TABLE
    # ---------------------------

    st.subheader("Sales Data")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

else:
    st.info(
        "Upload a file or connect to a database."
    )