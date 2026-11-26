
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import text
from src.database.connection import engine

# Page configuration
st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

#Refresh Button
if st.sidebar.button("Refresh Database Data"):
    st.cache_data.clear()
    st.rerun()

@st.cache_data(ttl=300)
def load_products():

    query = """
        SELECT
            product_id,
            product_name,
            product_price,
            currency,
            availability_status,
            stock_quantity,
            rating
        FROM products
    """

    with engine.connect() as connection:
        df = pd.read_sql(text(query), connection)

    return df


df = load_products()


st.title("RetailPulse")
st.caption("E-commerce Product Intelligence & Analytics Platform")

st.divider()

# Sidebar filters
st.sidebar.header("Product Filters")

availability_options = ["All"] + sorted(
    df["availability_status"].dropna().unique().tolist()
)

selected_availability = st.sidebar.selectbox(
    "Select Availability",
    availability_options
)

rating_options = ["All"] + sorted(
    df["rating"].dropna().unique().tolist()
)

selected_rating = st.sidebar.selectbox(
    "Select Rating",
    rating_options
)

search_product = st.sidebar.text_input(
    "Search Product Name"
)

st.sidebar.subheader("Price Range")

min_price = float(df["product_price"].min())
max_price = float(df["product_price"].max())

selected_price_range = st.sidebar.slider(
    "Select Price Range (£)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price)
)

# Apply filters
filtered_df = df.copy()

if selected_availability != "All":
    filtered_df = filtered_df[
        filtered_df["availability_status"] == selected_availability
    ]

if selected_rating != "All":
    filtered_df = filtered_df[
        filtered_df["rating"] == selected_rating
    ]

if search_product:
    filtered_df = filtered_df[
        filtered_df["product_name"].str.contains(
            search_product,
            case=False,
            na=False
        )
    ]

filtered_df = filtered_df[
    filtered_df["product_price"].between(
        selected_price_range[0],
        selected_price_range[1]
    )
]

st.write("Product data loaded successfully!")

st.subheader("Filtered Product Catalog")
st.write(f"Showing {len(filtered_df)} of {len(df)} products")

filter_percentage = (
    len(filtered_df) / len(df) * 100
    if len(df) > 0 else 0
)

st.progress(filter_percentage / 100)

st.caption(
    f"{filter_percentage:.1f}% of the complete product catalog matches your filters."
)

st.dataframe(filtered_df, use_container_width=True)

if not filtered_df.empty:

    # KPI metrics
    total_products = len(filtered_df)
    average_price = filtered_df["product_price"].mean()
    average_rating = filtered_df["rating"].mean()
    total_stock = filtered_df["stock_quantity"].sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", f"{total_products:,}")
    col2.metric("Average Price", f"£{average_price:.2f}")
    col3.metric("Average Rating", f"{average_rating:.2f} / 5")
    col4.metric("Total Stock", f"{total_stock:,}")

    # Price distribution
    st.subheader("Product Price Distribution")

    fig = px.histogram(
        filtered_df,
        x="product_price",
        nbins=20,
        title="Distribution of Product Prices"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Rating distribution
    st.subheader("Product Rating Distribution")

    rating_counts = (
        filtered_df["rating"].value_counts().sort_index().reset_index()
    )

    rating_counts.columns = ["Rating", "Total Products"]

    fig = px.bar(
        rating_counts,
        x="Rating",
        y="Total Products",
        title="Number of Products by Rating",
        text="Total Products"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Availability distribution
    st.subheader("Product Availability Analysis")

    availability_counts = (
        filtered_df["availability_status"].value_counts().reset_index()
    )

    availability_counts.columns = [
        "Availability Status",
        "Total Products"
    ]

    fig = px.pie(
        availability_counts,
        names="Availability Status",
        values="Total Products",
        title="Product Availability Distribution",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    # Top 10 expensive products
    st.subheader("Top 10 Most Expensive Products")

    top_products = filtered_df.nlargest(10, "product_price")

    fig = px.bar(
        top_products.sort_values("product_price"),
        x="product_price",
        y="product_name",
        orientation="h",
        title="Top 10 Products by Price"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Low stock products
    st.subheader("Low Stock Products")

    low_stock = filtered_df[
        filtered_df["stock_quantity"] <= 5
    ].sort_values("stock_quantity")

    fig = px.bar(
        low_stock,
        x="product_name",
        y="stock_quantity",
        title="Products with 5 or Fewer Units in Stock"
    )

    st.plotly_chart(fig, use_container_width=True)

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Products",
        data=csv_data,
        file_name="retailpulse_filtered_products.csv",
        mime="text/csv"
        )

else:
    st.warning("No products match the selected filters.")
