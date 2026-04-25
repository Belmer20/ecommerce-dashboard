import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="E-Commerce Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 E-Commerce Revenue Dashboard")
st.markdown("Analyze customer behavior and revenue performance across time, products, and regions.")
st.markdown("---")


st.sidebar.title("📊 Dashboard")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Customers", "Products"]
)

st.sidebar.markdown("---")

# Filters
st.sidebar.subheader("Filters")

df = pd.read_csv("data\online_retail_II.csv", encoding='ISO-8859-1')

df.dropna(subset=["Customer ID"], inplace=True)
df = df[(df["Quantity"] > 0) & (df["Price"] > 0)]

df["Revenue"] = df["Quantity"] * df["Price"]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.to_period("M")

countries = ["All"] + list(df["Country"].unique())
selected_country = st.sidebar.selectbox("Country", countries)

if selected_country != "All":
    df = df[df["Country"] == selected_country]


## page 1 `Overview`
if page == "Overview":

    st.title("📊 Revenue Overview")

    # KPIs
    total_revenue = df["Revenue"].sum()
    total_orders = df["Invoice"].nunique()
    total_customers = df["Customer ID"].nunique()
    avg_order = total_revenue / total_orders

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Revenue", f"${total_revenue:,.0f}")
    col2.metric("Orders", total_orders)
    col3.metric("Customers", total_customers)
    col4.metric("Avg Order", f"${avg_order:,.2f}")

    st.markdown("---")

    # Charts layout
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Revenue Trend")
        monthly = df.groupby("Month")["Revenue"].sum().sort_index()
        st.line_chart(monthly)

    with col2:
        st.subheader("🌍 Revenue by Country")
        country_rev = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(country_rev)


## page 2 `Customers`
elif page == "Customers":

    st.title("👥 Customer Insights")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top Customers")
        top_customers = df.groupby("Customer ID")["Revenue"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(top_customers)

    with col2:
        st.subheader("Customer Distribution")
        customer_orders = df.groupby("Customer ID")["Invoice"].nunique()
        st.bar_chart(customer_orders.head(10))

    st.markdown("---")

    st.subheader("Customer Revenue Distribution")
    st.write("Most revenue comes from a small number of customers (Pareto effect).")


## page 3 `Products`
elif page == "Products":

    st.title("🏆 Product Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top Products")
        top_products = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(top_products)

    with col2:
        st.subheader("Most Sold Products")
        top_qty = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)
        st.bar_chart(top_qty)

    st.markdown("---")

    st.subheader("Insights")
    st.write("A small subset of products drives the majority of revenue.")
