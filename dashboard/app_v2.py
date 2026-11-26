
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import text
from src.database.connection import engine


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="RetailPulse | Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)



# ==================================================
# REUSABLE PROFESSIONAL PAGE HEADER
# ==================================================

# def render_page_header(icon, title, description, color, background):

#     st.markdown(f"""
#     <div style="
#         display:flex;
#         align-items:center;
#         gap:15px;
#         margin-bottom:22px;
#         padding:8px 0 12px 0;
#     ">

#         <div style="
#             background:{background};
#             color:{color};
#             width:54px;
#             height:54px;
#             border-radius:14px;
#             display:flex;
#             align-items:center;
#             justify-content:center;
#             font-size:26px;
#             flex-shrink:0;
#         ">
#             {icon}
#         </div>

#         <div>
#             <div style="
#                 font-size:27px;
#                 font-weight:750;
#                 color:#172033;
#                 letter-spacing:-0.7px;
#             ">
#                 {title}
#             </div>

#             <div style="
#                 font-size:13px;
#                 color:#64748B;
#                 margin-top:4px;
#             ">
#                 {description}
#             </div>
#         </div>

#     </div>
#     """, unsafe_allow_html=True)

def render_page_header(icon, title, description, color, background):

    col1, col2 = st.columns([0.7, 9])

    with col1:
        st.markdown(
            f"""
            <div style="
                background:{background};
                color:{color};
                width:54px;
                height:54px;
                border-radius:14px;
                display:flex;
                align-items:center;
                justify-content:center;
                font-size:26px;
            ">
                {icon}
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(f"### {title}")
        st.caption(description)

    st.write("")


# ==================================================
# 2. PROFESSIONAL THEME
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FA;
    color: #172033;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF2;
}

[data-testid="stHeader"] {
    background-color: #F4F6FA;
}

.block-container {
    padding: 3rem 2.2rem 2rem 2.2rem;
    max-width: 1600px;
}

h1, h2, h3 {
    color: #172033;
    font-weight: 700;
}

.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF2;
    border-radius: 16px;
    padding: 22px;
    min-height: 175px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.04);
    transition: all 0.2s ease;
    position: relative;
    overflow: hidden;
}

.kpi-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.08);
    border-color: #CBD5E1;
}

.kpi-icon {
    width: 46px;
    height: 46px;
    border-radius: 13px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    margin-bottom: 17px;
}

.kpi-label {
    color: #64748B;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 7px;
}

.kpi-value {
    color: #172033;
    font-size: 29px;
    font-weight: 750;
    letter-spacing: -0.8px;
    line-height: 1.2;
    margin-bottom: 8px;
}

.kpi-description {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 500;
}

.stButton > button,
.stDownloadButton > button {
    background-color: #2563EB;
    color: #FFFFFF;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #1D4ED8;
    color: #FFFFFF;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF2;
    border-radius: 12px;
    padding: 18px;
}

hr {
    border-color: #E5EAF2;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. DATABASE CONNECTION
# ==================================================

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



# =========================
# PROFESSIONAL SIDEBAR
# =========================


# Initialize selected page
if "selected_page" not in st.session_state:
    st.session_state["selected_page"] = "Overview"


def update_page(page):
    st.session_state["selected_page"] = page


with st.sidebar:

    # SIDEBAR STYLING
    st.markdown("""
    <style>
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E5EAF2;
    }

    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.8rem;
    }

    .sidebar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 4px 2px 22px 2px;
    }

    .sidebar-logo {
        background: #2563EB;
        color: white;
        width: 43px;
        height: 43px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 23px;
    }

    .sidebar-brand-name {
        font-size: 21px;
        font-weight: 750;
        color: #172033;
        letter-spacing: -0.5px;
    }

    .sidebar-brand-subtitle {
        font-size: 9px;
        color: #94A3B8;
        letter-spacing: 1.3px;
        font-weight: 700;
    }

    .sidebar-section {
        color: #94A3B8;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1.2px;
        margin: 18px 0 9px 5px;
    }

    /* NAVIGATION BUTTONS */

    section[data-testid="stSidebar"] button {
        border-radius: 10px;
        min-height: 44px;
        font-weight: 600;
        text-align: left;
        transition: all 0.2s ease;
    }

    section[data-testid="stSidebar"] button[kind="secondary"] {
        background: transparent;
        color: #64748B;
        border: 1px solid transparent;
    }

    section[data-testid="stSidebar"] button[kind="secondary"]:hover {
        background: #F1F5F9;
        color: #172033;
        border-color: #E5EAF2;
    }

    section[data-testid="stSidebar"] button[kind="primary"] {
        background: #EAF1FF;
        color: #2563EB;
        border: 1px solid #D6E4FF;
        font-weight: 700;
    }

    .sidebar-system {
        background: #F8FAFC;
        border: 1px solid #E5EAF2;
        border-radius: 10px;
        padding: 12px;
        margin-top: 5px;
    }

    .sidebar-system-title {
        color: #64748B;
        font-size: 11px;
        font-weight: 600;
    }

    .sidebar-system-value {
        color: #172033;
        font-size: 13px;
        font-weight: 700;
        margin-top: 4px;
    }

    .sidebar-profile {
        display: flex;
        align-items: center;
        gap: 10px;
        border-top: 1px solid #E5EAF2;
        padding-top: 18px;
        margin-top: 22px;
    }

    .sidebar-avatar {
        background: #DBEAFE;
        color: #1D4ED8;
        width: 36px;
        height: 36px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 17px;
    }

    .sidebar-profile-name {
        color: #172033;
        font-size: 12px;
        font-weight: 700;
    }

    .sidebar-profile-role {
        color: #94A3B8;
        font-size: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

    # BRAND
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-logo">🛍️</div>
        <div>
            <div class="sidebar-brand-name">RetailPulse</div>
            <div class="sidebar-brand-subtitle">
                INTELLIGENCE PLATFORM
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-section">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    # NAVIGATION
    navigation = [
        ("Overview", "📊", "Overview"),
        ("Product Analytics", "📈", "Product Analytics"),
        ("Product Catalog", "📦", "Product Catalog"),
        ("Pipeline Monitoring", "⚙️", "Pipeline Monitoring")
    ]

    for page, icon, label in navigation:

        is_active = (
            st.session_state["selected_page"] == page
        )

        if st.button(
            f"{icon}   {label}",
            key=f"nav_{page}",
            use_container_width=True,
            type="primary" if is_active else "secondary",
            on_click=update_page,
            args=(page,)
        ):
            pass

    # SELECTED PAGE
    selected_page = st.session_state["selected_page"]

    st.markdown(
        '<div class="sidebar-section">SYSTEM</div>',
        unsafe_allow_html=True
    )

    # DATABASE INFORMATION
    st.markdown("""
    <div class="sidebar-system">
        <div class="sidebar-system-title">🗄️ DATA SOURCE</div>
        <div class="sidebar-system-value">PostgreSQL Database</div>
        <div style="color:#16A34A; font-size:11px; margin-top:5px;">
            ● Connected to RetailPulse
        </div>
    </div>
    """, unsafe_allow_html=True)

    # REFRESH BUTTON
    if st.button(
        "🔄  Refresh Database Data",
        use_container_width=True,
        key="sidebar_refresh"
    ):
        st.cache_data.clear()
        st.rerun()

    # PROFILE FOOTER
    st.markdown("""
    <div class="sidebar-profile">
        <div class="sidebar-avatar">👤</div>
        <div>
            <div class="sidebar-profile-name">RetailPulse User</div>
            <div class="sidebar-profile-role">Administrator</div>
        </div>
        <div style="margin-left:auto; color:#94A3B8;">⚙️</div>
    </div>
    """, unsafe_allow_html=True)



# ==================================================
# 5. TOP HEADER
# ==================================================

header_col1, header_col2 = st.columns([5, 1])

with header_col1:

    st.caption("RETAILPULSE  /  ANALYTICS WORKSPACE")

with header_col2:

    st.download_button(
        "⬇️ Download Report",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="retailpulse_report.csv",
        mime="text/csv",
        use_container_width=True
    )

st.divider()


# ==================================================
# 6. DATABASE STATUS
# ==================================================

if df.empty:

    st.warning("No product records found in the database.")

else:

    st.caption(
        f"Connected to PostgreSQL · {len(df):,} products loaded"
    )


# ==================================================
# 7. OVERVIEW PAGE
# ==================================================

if not df.empty and selected_page == "Overview":

    render_page_header(
    "📊",
    "Business Overview",
    "Monitor your retail performance and key business metrics.",
    "#2563EB",
    "#DBEAFE"
)

    # KPI calculations

    total_products = len(df)

    average_price = df["product_price"].mean()

    average_rating = df["rating"].mean()

    total_stock = df["stock_quantity"].sum()

    # KPI cards

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon"
                 style="background:#DBEAFE;color:#2563EB;">
                📦
            </div>
            <div class="kpi-label">Total Products</div>
            <div class="kpi-value">{total_products:,}</div>
            <div class="kpi-description">
                Products in database
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon"
                 style="background:#FFEDD5;color:#EA580C;">
                🏷️
            </div>
            <div class="kpi-label">Average Price</div>
            <div class="kpi-value">£{average_price:,.2f}</div>
            <div class="kpi-description">
                Average product listing price
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon"
                 style="background:#FEF3C7;color:#D97706;">
                ⭐
            </div>
            <div class="kpi-label">Average Rating</div>
            <div class="kpi-value">{average_rating:.2f}/5</div>
            <div class="kpi-description">
                Average product rating
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col4:

        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon"
                 style="background:#DCFCE7;color:#16A34A;">
                🏬
            </div>
            <div class="kpi-label">Total Stock</div>
            <div class="kpi-value">{total_stock:,}</div>
            <div class="kpi-description">
                Units currently listed
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.divider()

    # ----------------------------------------------
    # MAIN ANALYTICS ROW
    # ----------------------------------------------

    st.markdown(
        "<h3 style='color:#172033; margin-bottom:18px;'>Product Performance</h3>",
        unsafe_allow_html=True
    )

    chart_col1, chart_col2 = st.columns([2, 1])

    with chart_col1:

        st.markdown("""
        <div style="
        background:#FFFFFF;
        border:1px solid #E5EAF2;
        border-radius:14px;
        padding:18px 20px 5px 20px;
        box-shadow:0 3px 12px rgba(15,23,42,0.04);
        ">
        <div style="
            color:#172033;
            font-size:16px;
            font-weight:700;
            margin-bottom:12px;
        ">
            Product Price Distribution
        </div>
        </div>
        """, unsafe_allow_html=True)

        price_fig = px.histogram(
        df,
        x="product_price",
        nbins=25,
        color_discrete_sequence=["#2563EB"],
        template="plotly_white"
        )

        price_fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=20, b=20),
        xaxis_title="Product Price (£)",
        yaxis_title="Number of Products",
        showlegend=False
        )

        st.plotly_chart(
        price_fig,
        use_container_width=True,
        config={"displayModeBar": False}
        )

    with chart_col2:

        st.markdown("""
            <div style="
            background:#FFFFFF;
            border:1px solid #E5EAF2;
            border-radius:14px;
            padding:18px 20px 5px 20px;
            box-shadow:0 3px 12px rgba(15,23,42,0.04);
            ">
            <div style="
            color:#172033;
            font-size:16px;
            font-weight:700;
            margin-bottom:12px;
            ">
            Product Availability
            </div>
        </div>
        """, unsafe_allow_html=True)

        availability_counts = (
        df["availability_status"]
        .value_counts()
        .reset_index()
        )

        availability_counts.columns = [
        "Availability",
        "Products"
        ]

        availability_fig = px.pie(
        availability_counts,
        names="Availability",
        values="Products",
        hole=0.55,
        color_discrete_sequence=[
            "#2563EB",
            "#F97316",
            "#FBBF24"
        ],
        template="plotly_white"
        )

        availability_fig.update_layout(
        height=350,
        margin=dict(l=10, r=10, t=20, b=20),
        legend_title_text=""
        )

        st.plotly_chart(
        availability_fig,
        use_container_width=True,
        config={"displayModeBar": False}
        )

    st.divider()

    # ----------------------------------------------
    # SECOND ANALYTICS ROW
    # ----------------------------------------------

    st.markdown(
    "<h3 style='color:#172033; margin-bottom:18px;'>Product Insights</h3>",
    unsafe_allow_html=True
    )   

    chart_col3, chart_col4 = st.columns(2)

    with chart_col3:

        st.markdown("""
    <div style="
        background:#FFFFFF;
        border:1px solid #E5EAF2;
        border-radius:14px;
        padding:18px 20px 5px 20px;
        box-shadow:0 3px 12px rgba(15,23,42,0.04);
    ">
        <div style="
            color:#172033;
            font-size:16px;
            font-weight:700;
            margin-bottom:12px;
        ">
            Rating Distribution
        </div>
    </div>
    """, unsafe_allow_html=True)

        rating_counts = (
        df["rating"]
        .value_counts()
        .sort_index()
        .reset_index()
        )

        rating_counts.columns = [
        "Rating",
        "Products"
        ]

        rating_fig = px.bar(
        rating_counts,
        x="Rating",
        y="Products",
        text="Products",
        color_discrete_sequence=["#F97316"],
        template="plotly_white"
        )

        rating_fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=20, b=20),
        xaxis_title="Product Rating",
        yaxis_title="Number of Products",
        showlegend=False
        )

        st.plotly_chart(
        rating_fig,
        use_container_width=True,
        config={"displayModeBar": False}
        )

    with chart_col4:

        st.markdown("""
    <div style="
        background:#FFFFFF;
        border:1px solid #E5EAF2;
        border-radius:14px;
        padding:18px 20px 5px 20px;
        box-shadow:0 3px 12px rgba(15,23,42,0.04);
    ">
        <div style="
            color:#172033;
            font-size:16px;
            font-weight:700;
            margin-bottom:12px;
        ">
            Top 10 Most Expensive Products
        </div>
    </div>
        """, unsafe_allow_html=True)

        top_products = (
        df.nlargest(10, "product_price")
        .sort_values("product_price")
        )

        top_fig = px.bar(
        top_products,
        x="product_price",
        y="product_name",
        orientation="h",
        color_discrete_sequence=["#2563EB"],
        template="plotly_white"
        )

        top_fig.update_layout(
        height=350,
        margin=dict(l=20, r=20, t=20, b=20),
        xaxis_title="Price (£)",
        yaxis_title="",
        showlegend=False
        )

        st.plotly_chart(
        top_fig,
        use_container_width=True,
        config={"displayModeBar": False}
        )


# ==================================================
# 8. PRODUCT ANALYTICS PAGE
# ==================================================

elif not df.empty and selected_page == "Product Analytics":

    render_page_header(
    "📈",
    "Product Analytics",
    "Explore product pricing, ratings, inventory and performance trends.",
    "#9333EA",
    "#F3E8FF"
    )

    st.markdown(
        "<h3 style='color:#172033; margin-bottom:18px;'>"
        "Pricing & Inventory Analysis</h3>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

            st.markdown("**Price Distribution Across Ratings**")

            fig = px.box(
            df,
            x="rating",
            y="product_price",
            color="rating",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
            )

            fig.update_layout(
            height=400,
            margin=dict(l=20, r=20, t=25, b=20),
            xaxis_title="Product Rating",
            yaxis_title="Product Price (£)",
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
            )

            st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
            )

    with col2:

        st.markdown("**Inventory Stock Distribution**")

        fig = px.histogram(
            df,
            x="stock_quantity",
            nbins=20,
            color_discrete_sequence=["#16A34A"],
            template="plotly_white"
            )

        fig.update_layout(
            height=400,
            margin=dict(l=20, r=20, t=25, b=20),
            xaxis_title="Stock Quantity",
            yaxis_title="Number of Products",
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
            )

        st.plotly_chart(
            fig,
            use_container_width=True,
            config={"displayModeBar": False}
            )


# ==================================================
# 9. PRODUCT CATALOG PAGE
# ==================================================

elif not df.empty and selected_page == "Product Catalog":

    render_page_header(
        "📦",
        "Product Catalog",
        "Search, filter and manage your complete product inventory.",
        "#EA580C",
        "#FFEDD5"
    )

    st.markdown(
        "<h3 style='color:#172033; margin-bottom:18px;'>"
        "Product Inventory Management</h3>",
        unsafe_allow_html=True
    )

    # SEARCH AND FILTER PANEL
    with st.container(border=True):

        st.markdown("**Search & Filter Products**")

        filter_col1, filter_col2, filter_col3 = st.columns(
            [2, 1, 1]
        )

        with filter_col1:
            search = st.text_input(
                "Search Products",
                placeholder="🔍 Enter product name...",
                key="catalog_search"
            )

        with filter_col2:
            availability = st.selectbox(
                "Availability",
                ["All"] + sorted(
                    df["availability_status"]
                    .dropna()
                    .unique()
                    .tolist()
                ),
                key="catalog_availability"
            )

        with filter_col3:
            rating = st.selectbox(
                "Rating",
                ["All", 1, 2, 3, 4, 5],
                key="catalog_rating"
            )

    # APPLY FILTERS
    catalog_df = df.copy()

    if search:
        catalog_df = catalog_df[
            catalog_df["product_name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if availability != "All":
        catalog_df = catalog_df[
            catalog_df["availability_status"] == availability
        ]

    if rating != "All":
        catalog_df = catalog_df[
            catalog_df["rating"] == rating
        ]

    # PRODUCT SUMMARY
    st.divider()

    col1, col2 = st.columns(2)

    col1.metric(
        "Matching Products",
        f"{len(catalog_df):,}"
    )

    col2.metric(
        "Total Catalog Products",
        f"{len(df):,}"
    )

    st.markdown("### Product Listing")

    # PRODUCT COUNT
    st.markdown(
        f"""
        <div style="
            display:flex;
            justify-content:space-between;
            align-items:center;
            margin:18px 0 12px 0;
        ">
            <span style="
                font-size:15px;
                font-weight:650;
                color:#172033;
            ">
                Product Records
            </span>
            <span style="
                background:#EFF6FF;
                color:#2563EB;
                padding:6px 12px;
                border-radius:8px;
                font-size:12px;
                font-weight:650;
            ">
                {len(catalog_df):,} products found
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # PRODUCT TABLE
    if not catalog_df.empty:

        st.dataframe(
            catalog_df,
            use_container_width=True,
            hide_index=True,
            height=500,
            column_config={

                "product_id": st.column_config.TextColumn(
                    "Product ID",
                    width="small"
                ),

                "product_name": st.column_config.TextColumn(
                    "Product Name",
                    width="large"
                ),

                "product_price": st.column_config.NumberColumn(
                    "Price (£)",
                    format="£%.2f",
                    width="medium"
                ),

                "currency": st.column_config.TextColumn(
                    "Currency",
                    width="small"
                ),

                "availability_status": st.column_config.TextColumn(
                    "Availability",
                    width="medium"
                ),

                "stock_quantity": st.column_config.NumberColumn(
                    "Stock",
                    format="%d",
                    width="small"
                ),

                "rating": st.column_config.NumberColumn(
                    "Rating",
                    format="%d ⭐",
                    width="small"
                )
            }
        )

    else:

        st.info(
            "No products found. Try changing your search or filter selections."
        )

    # CSV DOWNLOAD
    csv_data = catalog_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "📥 Download Product Catalog",
        data=csv_data,
        file_name="retailpulse_product_catalog.csv",
        mime="text/csv"
    )


# ==================================================
# 10. PIPELINE MONITORING PAGE
# ==================================================


elif not df.empty and selected_page == "Pipeline Monitoring":

    render_page_header(
        "⚙️",
        "Pipeline Monitoring",
        "Track automated pipeline executions, failures and operational health.",
        "#16A34A",
        "#DCFCE7"
    )

    try:

        pipeline_query = """
            SELECT
                run_id,
                pipeline_name,
                start_time,
                end_time,
                status,
                failed_stage,
                duration_seconds
            FROM pipeline_runs
            ORDER BY run_id DESC
            LIMIT 20
        """

        with engine.connect() as connection:

            pipeline_df = pd.read_sql(
                text(pipeline_query),
                connection
            )

        # PIPELINE EXECUTION OVERVIEW

        st.markdown(
            "<h3 style='color:#172033; margin-bottom:18px;'>"
            "Pipeline Execution Overview</h3>",
            unsafe_allow_html=True
        )

        total_runs = len(pipeline_df)

        successful_runs = (
            pipeline_df["status"] == "SUCCESS"
        ).sum()

        failed_runs = (
            pipeline_df["status"] == "FAILED"
        ).sum()

        success_rate = (
            (successful_runs / total_runs) * 100
            if total_runs > 0 else 0
        )

        # KPI CARDS

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Recent Runs",
            f"{total_runs:,}",
            help="Number of recent pipeline executions loaded."
        )

        col2.metric(
            "Successful Runs",
            f"{successful_runs:,}",
            help="Executions completed successfully."
        )

        col3.metric(
            "Failed Runs",
            f"{failed_runs:,}",
            help="Executions that encountered failures."
        )

        col4.metric(
            "Success Rate",
            f"{success_rate:.1f}%",
            help="Percentage of successful executions."
        )

                # PIPELINE STATUS DISTRIBUTION

        st.markdown(
            "<h3 style='color:#172033; margin-bottom:15px;'>"
            "Execution Status Distribution</h3>",
            unsafe_allow_html=True
        )

        status_counts = (
            pipeline_df["status"]
            .value_counts()
            .reset_index()
        )

        status_counts.columns = ["Status", "Executions"]

        if not status_counts.empty:

            fig = px.pie(
                status_counts,
                names="Status",
                values="Executions",
                hole=0.55,
                color="Status",
                color_discrete_map={
                    "SUCCESS": "#34F47A",
                    "FAILED": "#EF4444"
                }
            )

            fig.update_layout(
                height=350,
                margin=dict(l=20, r=20, t=20, b=20),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                legend_title_text="Execution Status"
            )

            fig.update_traces(
                textinfo="percent+label",
                textposition="inside"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.divider()

        # EXECUTION HISTORY

        st.markdown(
            "<h3 style='color:#172033; margin-bottom:15px;'>"
            "Recent Pipeline Executions</h3>",
            unsafe_allow_html=True
        )

        if not pipeline_df.empty:

            display_df = pipeline_df.copy()

            display_df["status"] = display_df["status"].map(
                lambda value: (
                    f"🟢 {value}"
                    if value == "SUCCESS"
                    else f"🔴 {value}"
                    if value == "FAILED"
                    else f"🟡 {value}"
                )
            )

            if "duration_seconds" in display_df.columns:

                display_df["duration_seconds"] = (
                    display_df["duration_seconds"].apply(
                        lambda value: (
                            f"{value:.2f} sec"
                            if pd.notna(value)
                            else "—"
                        )
                    )
                )

            st.dataframe(
                display_df,
                use_container_width=True,
                hide_index=True,
                height=450,
                column_config={

                    "run_id": st.column_config.NumberColumn(
                        "Run ID",
                        format="%d",
                        width="small"
                    ),

                    "pipeline_name": st.column_config.TextColumn(
                        "Pipeline",
                        width="medium"
                    ),

                    "start_time": st.column_config.DatetimeColumn(
                        "Start Time",
                        format="DD MMM YYYY, HH:mm:ss",
                        width="medium"
                    ),

                    "end_time": st.column_config.DatetimeColumn(
                        "End Time",
                        format="DD MMM YYYY, HH:mm:ss",
                        width="medium"
                    ),

                    "status": st.column_config.TextColumn(
                        "Status",
                        width="small"
                    ),

                    "failed_stage": st.column_config.TextColumn(
                        "Failed Stage",
                        width="medium"
                    ),

                    "duration_seconds": st.column_config.TextColumn(
                        "Duration",
                        width="small"
                    )
                }
            )

            # CSV EXPORT

            csv_data = pipeline_df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "📥 Download Pipeline History",
                data=csv_data,
                file_name="retailpulse_pipeline_history.csv",
                mime="text/csv"
            )

        else:

            st.info(
                "No pipeline execution history is available yet."
            )

    except Exception as error:

        st.error(
            f"Unable to load pipeline history: {error}"
        )
