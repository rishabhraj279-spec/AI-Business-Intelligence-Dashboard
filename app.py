import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="AI Business Intelligence",
    page_icon="📊",
    layout="wide"
)

# Dashboard styling
st.title("📊 AI Business Intelligence Dashboard")
st.caption("Retail Sales Analytics | Interactive Business Insights")

# Load dataset
@st.cache_data
def load_data():
    project_dir = Path(__file__).parent

    candidates = [
        project_dir / "data" / "cleaned_online_retail.csv",
        project_dir / "data" / "online_retail.csv",
        project_dir / "online_retail_sample.csv",
    ]

    for file in candidates:
        if file.exists():
            df = pd.read_csv(file, encoding="latin1")
            break
    else:
        raise FileNotFoundError(
            "Dataset not found inside the data folder."
        )

    df.columns = df.columns.str.strip()

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    df = df.dropna(subset=["InvoiceDate", "Country"])

    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    return df


try:
    df = load_data()

    # Sidebar filters
    st.sidebar.header("Dashboard Filters")

    countries = sorted(df["Country"].unique())

    selected_countries = st.sidebar.multiselect(
        "Select Countries",
        countries,
        default=countries
    )

    filtered_df = df[
        df["Country"].isin(selected_countries)
    ]

    # KPI metrics
    st.subheader("Business Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Revenue",
        f"£{filtered_df['Revenue'].sum():,.2f}"
    )

    col2.metric(
        "Total Orders",
        f"{filtered_df['InvoiceNo'].nunique():,}"
    )

    col3.metric(
        "Total Customers",
        f"{filtered_df['CustomerID'].nunique():,}"
    )

    col4.metric(
        "Products Sold",
        f"{filtered_df['Quantity'].sum():,}"
    )

    st.divider()

    # Revenue by country
    st.subheader("🌍 Revenue by Country")

    country_sales = (
        filtered_df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig1 = px.bar(
        country_sales,
        x="Country",
        y="Revenue",
        color="Revenue",
        title="Top 10 Countries by Revenue"
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Monthly revenue
    st.subheader("📈 Monthly Revenue Trend")

    monthly = filtered_df.copy()

    monthly["Month"] = (
        monthly["InvoiceDate"].dt.to_period("M").astype(str)
    )

    monthly_sales = (
        monthly.groupby("Month")["Revenue"]
        .sum()
        .reset_index()
    )

    fig2 = px.line(
        monthly_sales,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Sales Performance"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Top products
    st.subheader("🏆 Top 10 Products")

    products = (
        filtered_df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig3 = px.bar(
        products,
        x="Revenue",
        y="Description",
        orientation="h",
        title="Top Products by Revenue"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Data table
    st.subheader("📋 Sales Data Preview")

    st.dataframe(
        filtered_df.head(100),
        use_container_width=True
    )

    # Download filtered data
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Filtered Data",
        csv,
        "filtered_retail_data.csv",
        "text/csv"
    )

except Exception as e:
    st.error(f"Dashboard error: {e}")
    # AI BUSINESS INSIGHTS
st.divider()
st.header("🤖 AI Business Insights")

if not filtered_df.empty:

    # Top country
    country_sales = filtered_df.groupby("Country")["Revenue"].sum()
    top_country = country_sales.idxmax()

    # Top product
    product_sales = filtered_df.groupby("Description")["Revenue"].sum()
    top_product = product_sales.idxmax()

    # Top customer
    customer_sales = filtered_df.groupby("CustomerID")["Revenue"].sum()
    top_customer = customer_sales.idxmax()

    # Display insights
    st.subheader("📊 Key Business Findings")

    st.success(f"Highest revenue country: {top_country}")
    st.info(f"Best revenue-generating product: {top_product}")
    st.warning(f"Top customer by revenue: {top_customer}")

    st.write(
        "💡 Business Recommendation: Focus on your highest-performing "
        "country and products to improve sales and customer retention."
    )

else:
    st.warning("No sales data available for insights.")
    
