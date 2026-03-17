import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px

# Page setup
st.set_page_config(page_title="E-Commerce ETL Dashboard", layout="wide")

st.title("📊 Enterprise E-Commerce ETL Dashboard")

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
def load_data():
    conn = psycopg2.connect(
        host="localhost",
        port="5433",
        database="airflow",
        user="airflow",
        password="airflow"
    )

    query = "SELECT * FROM cleaned_orders"
    df = pd.read_sql(query, conn)

    conn.close()
    return df


try:

    # Load data
    df = load_data()

    st.success("✅ Data Loaded Successfully")

    # Create Revenue column
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    # Convert date
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Save original data before filtering
    df_original = df.copy()

    # -----------------------------
    # FILTER
    # -----------------------------
    st.sidebar.header("🔍 Filter Data")

    country_filter = st.sidebar.selectbox(
        "Select Country",
        ["All"] + sorted(df["Country"].dropna().unique())
    )

    if country_filter != "All":
        df = df[df["Country"] == country_filter]

    # -----------------------------
    # RAW DATA
    # -----------------------------
    st.subheader("📄 Raw Data Preview")
    st.dataframe(df.head())

    # -----------------------------
    # METRICS
    # -----------------------------
    st.subheader("📈 Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Orders", len(df))
    col2.metric("Total Revenue", f"₹ {df['Revenue'].sum():,.2f}")
    col3.metric("Average Price", f"₹ {df['UnitPrice'].mean():,.2f}")
    col4.metric("Total Customers", df["CustomerID"].nunique())

    # -----------------------------
    # SALES BY COUNTRY
    # -----------------------------
    st.subheader("🌍 Sales by Country")

    country_sales = df.groupby("Country")["Revenue"].sum().reset_index()

    fig_country = px.bar(
        country_sales,
        x="Country",
        y="Revenue",
        title="Total Revenue by Country"
    )

    st.plotly_chart(fig_country, use_container_width=True)

    # -----------------------------
    # MONTHLY SALES TREND
    # -----------------------------
    st.subheader("📈 Monthly Revenue Trend")

    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    monthly_sales = df.groupby("Month")["Revenue"].sum().reset_index()

    fig_month = px.line(
        monthly_sales,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue"
    )

    st.plotly_chart(fig_month, use_container_width=True)

    # -----------------------------
    # TOP PRODUCTS
    # -----------------------------
    st.subheader("🏆 Top 10 Products")

    top_products = (
        df.groupby("Description")["Revenue"]
        .sum()
        .nlargest(10)
        .reset_index()
    )

    fig_products = px.bar(
        top_products,
        x="Revenue",
        y="Description",
        orientation="h",
        title="Top Products by Revenue"
    )

    st.plotly_chart(fig_products, use_container_width=True)

    # -----------------------------
    # PIE CHART
    # -----------------------------
    st.subheader("🥧 Revenue Distribution by Country")

    total_revenue = df_original["Revenue"].sum()

    pie_data = df.groupby("Country")["Revenue"].sum().reset_index()

    pie_data["Share %"] = (pie_data["Revenue"] / total_revenue) * 100

    fig_pie = px.pie(
        pie_data,
        names="Country",
        values="Share %",
        title="Revenue Share by Country"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

except Exception as e:

    st.error("⚠️ Could not connect to database or table.")
    st.write(e)