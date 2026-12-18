
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Recommendations | Olist",
    page_icon="💡",
    layout="wide"
)


# ==========================================
# PAGE HEADER
# ==========================================

st.title("💡 Business Recommendations")

st.markdown(
    "Explore product performance, category sales value, "
    "sales trends and data-driven business opportunities."
)

st.divider()


# ==========================================
# DATABASE CONNECTION AND DATA LOADING
# ==========================================

@st.cache_data(ttl=300)
def load_data():

    connection = get_connection()

    if connection is None:
        raise ConnectionError("MySQL connection failed.")

    try:

        # 1. TOP 10 PRODUCTS BY SALES VALUE

        revenue_query = """
        SELECT
            oi.product_id,
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            ) AS category,
            COUNT(*) AS items_sold,
            ROUND(SUM(oi.price), 2) AS revenue
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        GROUP BY
            oi.product_id,
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            )
        ORDER BY revenue DESC
        LIMIT 10
        """

        revenue_df = pd.read_sql(
            revenue_query,
            connection
        )


        # 2. TOP 10 PRODUCTS BY SALES VOLUME

        volume_query = """
        SELECT
            oi.product_id,
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            ) AS category,
            COUNT(*) AS total_items_sold,
            ROUND(SUM(oi.price), 2) AS total_revenue
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        GROUP BY
            oi.product_id,
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            )
        ORDER BY total_items_sold DESC
        LIMIT 10
        """

        volume_df = pd.read_sql(
            volume_query,
            connection
        )


        # 3. PRODUCT CATEGORY PERFORMANCE

        category_query = """
        SELECT
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            ) AS category,
            COUNT(*) AS total_items_sold,
            COUNT(DISTINCT oi.product_id) AS unique_products,
            ROUND(SUM(oi.price), 2) AS total_revenue,
            ROUND(AVG(oi.price), 2) AS average_item_price
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        GROUP BY
            COALESCE(
                NULLIF(TRIM(p.product_category_name), ''),
                'Unknown'
            )
        ORDER BY total_revenue DESC
        """

        category_df = pd.read_sql(
            category_query,
            connection
        )


        # 4. CATEGORY REVENUE CONTRIBUTION

        contribution_df = category_df[
            ["category", "total_revenue"]
        ].copy()

        grand_total = contribution_df[
            "total_revenue"
        ].sum()

        if grand_total > 0:

            contribution_df["revenue_percentage"] = (
                contribution_df["total_revenue"]
                / grand_total * 100
            ).round(2)

        else:

            contribution_df["revenue_percentage"] = 0.0

        contribution_df = contribution_df.sort_values(
            "revenue_percentage",
            ascending=False
        ).reset_index(drop=True)


        return (
            revenue_df,
            volume_df,
            category_df,
            contribution_df
        )

    finally:

        connection.close()


# ==========================================
# LOAD DATA
# ==========================================

try:

    (
        revenue_df,
        volume_df,
        category_df,
        contribution_df
    ) = load_data()

except Exception as error:

    st.error(
        f"Error loading Recommendations page: {error}"
    )

    st.stop()


# ==========================================
# DATA VALIDATION
# ==========================================

if (
    revenue_df.empty
    or volume_df.empty
    or category_df.empty
    or contribution_df.empty
):

    st.warning(
        "No product analysis data is available."
    )

    st.stop()


# ==========================================
# SECTION 1
# TOP 10 PRODUCTS BY REVENUE
# ==========================================

st.header("1. Top 10 Products by Revenue")

st.markdown(
    "Identify products generating the highest item sales value."
)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Highest Product Sales Value",
        f"R$ {revenue_df['revenue'].max():,.2f}"
    )

with col2:

    st.metric(
        "Products Analyzed",
        len(revenue_df)
    )


fig_revenue = px.bar(
    revenue_df,
    x="revenue",
    y="product_id",
    color="category",
    orientation="h",
    title="Top 10 Products by Sales Value",
    labels={
        "revenue": "Item Sales Value (R$)",
        "product_id": "Product ID",
        "category": "Category"
    }
)

fig_revenue.update_layout(
    yaxis={"categoryorder": "total ascending"},
    height=500
)

st.plotly_chart(
    fig_revenue,
    use_container_width=True
)


st.subheader("Revenue Product Details")

display_revenue = revenue_df.copy()

display_revenue["revenue"] = (
    display_revenue["revenue"]
    .map(lambda x: f"R$ {x:,.2f}")
)

st.dataframe(
    display_revenue,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# SECTION 2
# TOP 10 PRODUCTS BY SALES VOLUME
# ==========================================

st.divider()

st.header("2. Top 10 Products by Sales Volume")

st.markdown(
    "Identify the products with the highest number of items sold."
)

top_volume = volume_df.iloc[0]

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Highest Sales Volume",
        f"{int(volume_df['total_items_sold'].max()):,} items"
    )

with col2:

    st.metric(
        "Top-Selling Product",
        top_volume["product_id"]
    )


fig_volume = px.bar(
    volume_df,
    x="total_items_sold",
    y="product_id",
    color="category",
    orientation="h",
    title="Top 10 Products by Sales Volume",
    labels={
        "total_items_sold": "Items Sold",
        "product_id": "Product ID",
        "category": "Category"
    }
)

fig_volume.update_layout(
    yaxis={"categoryorder": "total ascending"},
    height=500
)

st.plotly_chart(
    fig_volume,
    use_container_width=True
)


st.subheader("Sales Volume Details")

display_volume = volume_df.copy()

display_volume["total_revenue"] = (
    display_volume["total_revenue"]
    .map(lambda x: f"R$ {x:,.2f}")
)

st.dataframe(
    display_volume,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# SECTION 3
# PRODUCT CATEGORY PERFORMANCE
# ==========================================

st.divider()

st.header("3. Product Category Performance")

st.markdown(
    "Compare categories using sales value, sales volume, "
    "product count and average item price."
)


top_category = category_df.iloc[0]

highest_volume_category = category_df.loc[
    category_df["total_items_sold"].idxmax()
]

highest_price_category = category_df.loc[
    category_df["average_item_price"].idxmax()
]


col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Highest Sales Value Category",
        top_category["category"],
        f"R$ {top_category['total_revenue']:,.2f}"
    )

with col2:

    st.metric(
        "Highest Sales Volume",
        highest_volume_category["category"],
        f"{highest_volume_category['total_items_sold']:,} items"
    )

with col3:

    st.metric(
        "Highest Average Item Price",
        highest_price_category["category"],
        f"R$ {highest_price_category['average_item_price']:,.2f}"
    )


# TOP 15 CATEGORIES BY SALES VALUE

fig_category = px.bar(
    category_df.head(15),
    x="total_revenue",
    y="category",
    orientation="h",
    title="Top 15 Categories by Sales Value",
    color="total_revenue",
    labels={
        "total_revenue": "Item Sales Value (R$)",
        "category": "Product Category"
    }
)

fig_category.update_layout(
    yaxis={"categoryorder": "total ascending"},
    height=600
)

st.plotly_chart(
    fig_category,
    use_container_width=True
)


# TOP 15 CATEGORIES BY VOLUME

category_volume_sorted = category_df.sort_values(
    "total_items_sold",
    ascending=False
).head(15)


fig_category_volume = px.bar(
    category_volume_sorted,
    x="total_items_sold",
    y="category",
    orientation="h",
    title="Top 15 Categories by Sales Volume",
    labels={
        "total_items_sold": "Items Sold",
        "category": "Product Category"
    }
)

fig_category_volume.update_layout(
    yaxis={"categoryorder": "total ascending"},
    height=600
)

st.plotly_chart(
    fig_category_volume,
    use_container_width=True
)


st.subheader("Complete Category Performance")

display_category = category_df.copy()

display_category["total_revenue"] = (
    display_category["total_revenue"]
    .map(lambda x: f"R$ {x:,.2f}")
)

display_category["average_item_price"] = (
    display_category["average_item_price"]
    .map(lambda x: f"R$ {x:,.2f}")
)

st.dataframe(
    display_category,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# SECTION 4
# REVENUE CONTRIBUTION BY CATEGORY
# ==========================================

st.divider()

st.header("4. Revenue Contribution by Category")

st.markdown(
    "Understand how much each product category contributes "
    "to total product item sales value."
)


fig_contribution = px.pie(
    contribution_df,
    names="category",
    values="total_revenue",
    hole=0.45,
    title="Item Sales Value Share by Product Category"
)

fig_contribution.update_traces(
    textposition="inside",
    textinfo="percent"
)

fig_contribution.update_layout(
    height=650
)

st.plotly_chart(
    fig_contribution,
    use_container_width=True
)


top5_share = contribution_df.head(5)[
    "revenue_percentage"
].sum()

top10_share = contribution_df.head(10)[
    "revenue_percentage"
].sum()


col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Top 5 Categories Sales Value Share",
        f"{top5_share:.2f}%"
    )

with col2:

    st.metric(
        "Top 10 Categories Sales Value Share",
        f"{top10_share:.2f}%"
    )


st.subheader("Category Revenue Contribution")

display_contribution = contribution_df.copy()

display_contribution["total_revenue"] = (
    display_contribution["total_revenue"]
    .map(lambda x: f"R$ {x:,.2f}")
)

display_contribution["revenue_percentage"] = (
    display_contribution["revenue_percentage"]
    .map(lambda x: f"{x:.2f}%")
)

st.dataframe(
    display_contribution,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# SECTION 5
# BUSINESS RECOMMENDATIONS
# ==========================================

st.divider()

st.header("5. Business Recommendations")

st.markdown(
    "Practical recommendations based on observed product "
    "sales value, sales volume and category performance."
)


# ==========================================
# DYNAMIC CATEGORY INSIGHTS
# ==========================================

beauty = category_df[
    category_df["category"] == "beleza_saude"
]

bed_bath = category_df[
    category_df["category"] == "cama_mesa_banho"
]

watches = category_df[
    category_df["category"] == "relogios_presentes"
]

electronics = category_df[
    category_df["category"] == "eletronicos"
]

computers = category_df[
    category_df["category"] == "informatica_acessorios"
]

cool_stuff = category_df[
    category_df["category"] == "cool_stuff"
]


recommendations = []


if not beauty.empty:

    row = beauty.iloc[0]

    recommendations.append({
        "Category": "Beauty & Health",
        "Finding": (
            f"Highest category sales value: "
            f"R$ {row['total_revenue']:,.2f}."
        ),
        "Recommendation": (
            "Prioritize performance monitoring and evaluate "
            "opportunities to expand successful products."
        )
    })


if not bed_bath.empty:

    row = bed_bath.iloc[0]

    recommendations.append({
        "Category": "Bed, Bath & Table",
        "Finding": (
            f"Highest category sales volume: "
            f"{row['total_items_sold']:,} items."
        ),
        "Recommendation": (
            "Review product demand and use sales volume "
            "to support purchasing and assortment planning."
        )
    })


if not watches.empty:

    row = watches.iloc[0]

    recommendations.append({
        "Category": "Watches & Gifts",
        "Finding": (
            f"Average item price: "
            f"R$ {row['average_item_price']:,.2f}."
        ),
        "Recommendation": (
            "Monitor higher-priced products and identify "
            "the products contributing most to category sales value."
        )
    })


if not computers.empty:

    row = computers.iloc[0]

    recommendations.append({
        "Category": "Computers & Accessories",
        "Finding": (
            f"Category sales value: "
            f"R$ {row['total_revenue']:,.2f}."
        ),
        "Recommendation": (
            "Track product-level sales and identify "
            "opportunities to improve category performance."
        )
    })


if not cool_stuff.empty:

    row = cool_stuff.iloc[0]

    recommendations.append({
        "Category": "Cool Stuff",
        "Finding": (
            f"Average item price: "
            f"R$ {row['average_item_price']:,.2f}."
        ),
        "Recommendation": (
            "Compare higher-priced products with their sales "
            "volume before making assortment decisions."
        )
    })


if not electronics.empty:

    row = electronics.iloc[0]

    recommendations.append({
        "Category": "Electronics",
        "Finding": (
            f"Category sales value: "
            f"R$ {row['total_revenue']:,.2f}."
        ),
        "Recommendation": (
            "Investigate product assortment and customer demand "
            "to understand its sales performance."
        )
    })


for recommendation in recommendations:

    with st.expander(
        f"📌 {recommendation['Category']}",
        expanded=True
    ):

        st.markdown(
            f"**Data Finding:** {recommendation['Finding']}"
        )

        st.markdown(
            f"**Business Recommendation:** "
            f"{recommendation['Recommendation']}"
        )


# ==========================================
# EXECUTIVE BUSINESS SUMMARY
# ==========================================

st.divider()

st.subheader("Executive Business Summary")

st.markdown(
    f"""
    - **Sales Value Leader:** {top_category['category']}
      with R$ {top_category['total_revenue']:,.2f}.

    - **Sales Volume Leader:** {highest_volume_category['category']}
      with {highest_volume_category['total_items_sold']:,} items sold.

    - **Highest Average Item Price:** {highest_price_category['category']}
      at R$ {highest_price_category['average_item_price']:,.2f}.

    - **Top 5 Category Contribution:** {top5_share:.2f}% of total
      item sales value.

    - **Top 10 Category Contribution:** {top10_share:.2f}% of total
      item sales value.
    """
)


st.info(
    "This analysis uses order_items.price as item sales value. "
    "It does not calculate profit or total order payment value. "
    "Profit margins, inventory availability, marketing performance "
    "and customer conversion data are not included."
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Olist E-commerce Customer Intelligence Platform | "
    "Recommendations & Product Performance Analysis"
)

