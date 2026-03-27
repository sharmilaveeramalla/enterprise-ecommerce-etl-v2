import streamlit as st
import psycopg2
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="E-Commerce Dashboard",
    layout="wide",
    page_icon="📊"
)

# Custom CSS (extra styling)
st.markdown("""
<style>
.big-title {
    font-size: 40px;
    font-weight: bold;
    color: #00C9A7;
}
.card {
    padding: 15px;
    border-radius: 10px;
    background-color: #1A1D24;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="big-title">📊 Enterprise E-Commerce ETL Dashboard</p>', unsafe_allow_html=True)

# -----------------------------
# DATABASE
# -----------------------------
@st.cache_data
def load_data():
    conn = psycopg2.connect(
        host="localhost",
        database="airflow",
        user="airflow",
        password="airflow",
        port="5433"
    )

    df = pd.read_sql("SELECT * FROM cleaned_data", conn)
    conn.close()
    return df

try:
    df = load_data()

    st.success("✅ Data Loaded Successfully")

    # Data prep
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

    df_original = df.copy()

    # -----------------------------
    # SIDEBAR
    # -----------------------------
    st.sidebar.header("🔍 Filters")

    country_filter = st.sidebar.selectbox(
        "🌍 Country",
        ["All"] + sorted(df["Country"].dropna().unique())
    )

    if country_filter != "All":
        df = df[df["Country"] == country_filter]

    # -----------------------------
    # METRICS
    # -----------------------------
    st.subheader("📈 Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📦 Orders", len(df))
    col2.metric("💰 Revenue", f"₹ {df['Revenue'].sum():,.2f}")
    col3.metric("💵 Avg Price", f"₹ {df['UnitPrice'].mean():,.2f}")
    col4.metric("👥 Customers", df["CustomerID"].nunique())

    # -----------------------------
    # INSIGHTS
    # -----------------------------
    st.subheader("💡 Insights")

    top_country = df.groupby("Country")["Revenue"].sum().idxmax()
    st.info(f"🌍 Top Country: {top_country}")

    # -----------------------------
    # COUNTRY BAR
    # -----------------------------
    st.subheader("🌍 Sales by Country")

    country_sales = df.groupby("Country")["Revenue"].sum().reset_index()

    fig1 = px.bar(
        country_sales,
        x="Country",
        y="Revenue",
        color="Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # -----------------------------
    # MONTHLY TREND
    # -----------------------------
    st.subheader("📈 Monthly Trend")

    monthly = df.groupby("Month")["Revenue"].sum().reset_index()

    fig2 = px.line(
        monthly,
        x="Month",
        y="Revenue",
        markers=True,
        template="plotly_dark"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # -----------------------------
    # TOP PRODUCTS
    # -----------------------------
    st.subheader("🏆 Top Products")

    top_products = df.groupby("Description")["Revenue"].sum().nlargest(10).reset_index()

    fig3 = px.bar(
        top_products,
        x="Revenue",
        y="Description",
        orientation="h",
        color="Revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # -----------------------------
    # CLEAN PIE (FIXED)
    # -----------------------------
    st.subheader("🥧 Revenue Distribution")

    pie_data = df.groupby("Country")["Revenue"].sum().reset_index()
    pie_data = pie_data.sort_values(by="Revenue", ascending=False)

    top_data = pie_data.head(5)
    others = pd.DataFrame({
        "Country": ["Others"],
        "Revenue": [pie_data["Revenue"][5:].sum()]
    })

    final_pie = pd.concat([top_data, others])

    fig4 = px.pie(
        final_pie,
        names="Country",
        values="Revenue",
        hole=0.4,
        template="plotly_dark"
    )

    fig4.update_traces(textinfo='percent+label')

    st.plotly_chart(fig4, use_container_width=True)

    # -----------------------------
    # DOWNLOAD
    # -----------------------------
    st.download_button(
        "⬇ Download CSV",
        df.to_csv(index=False),
        file_name="data.csv"
    )

except Exception as e:
    st.error("⚠️ Database error")
    st.write(e)