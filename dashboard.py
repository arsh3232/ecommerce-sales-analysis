

import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="📊",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    color: #172554;
    font-weight: 800;
}
.metric-card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.metric-label {
    color: #64748B;
    font-size: 14px;
}
.metric-value {
    color: #172554;
    font-size: 25px;
    font-weight: 750;
}
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    data = pd.read_csv("data/cleaned_online_retail.csv")
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    data["Country"] = data["Country"].fillna("Unknown")
    data["Description"] = data["Description"].fillna("Unknown")
    return data

df = load_data()

# Header
st.title("📊 E-Commerce Sales Dashboard")
st.caption("Business Performance | Sales Analytics | Customer Insights")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

countries = ["All Countries"] + sorted(df["Country"].unique().tolist())

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries
)

min_date = df["InvoiceDate"].min().date()
max_date = df["InvoiceDate"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered = df.copy()

if selected_country != "All Countries":
    filtered = filtered[filtered["Country"] == selected_country]

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[
        (filtered["InvoiceDate"].dt.date >= start_date) &
        (filtered["InvoiceDate"].dt.date <= end_date)
    ]

if filtered.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# KPI calculations
revenue = filtered["Revenue"].sum()
orders = filtered["InvoiceNo"].nunique()
customers = filtered["CustomerID"].nunique()
avg_order = revenue / orders if orders else 0

# KPI cards
st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

metrics = [
    (c1, "TOTAL REVENUE", f"£{revenue:,.2f}"),
    (c2, "TOTAL ORDERS", f"{orders:,}"),
    (c3, "TOTAL CUSTOMERS", f"{customers:,}"),
    (c4, "AVERAGE ORDER VALUE", f"£{avg_order:,.2f}")
]

for col, label, value in metrics:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# Monthly Revenue
st.subheader("Monthly Revenue Trend")

filtered["Month"] = filtered["InvoiceDate"].dt.to_period("M").astype(str)

monthly = (
    filtered.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
    .set_index("Month")
)

st.line_chart(monthly, height=320)

# Product and country analysis
left, right = st.columns(2)

with left:
    st.subheader("Top 10 Selling Products")

    products = (
        filtered.groupby("Description")["Quantity"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    st.bar_chart(products, height=350)

with right:
    st.subheader("Top 10 Countries by Revenue")

    country_sales = (
        filtered.groupby("Country")["Revenue"]
        .sum()
        .nlargest(10)
        .sort_values()
    )

    st.bar_chart(country_sales, height=350)

# Detailed data
st.divider()
st.subheader("Sales Data Preview")

st.dataframe(
    filtered.head(100),
    use_container_width=True,
    hide_index=True
)

st.caption("E-Commerce Sales Analysis | Python • Pandas • Streamlit • SQL")
