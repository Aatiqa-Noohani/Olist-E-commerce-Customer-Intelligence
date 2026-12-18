
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Churn Intelligence | Olist",
    page_icon="🎯",
    layout="wide"
)


# ==========================================
# PAGE HEADER
# ==========================================

st.title("🎯 Customer Churn Intelligence")

st.markdown(
    """
    Analyze customer inactivity, historical purchase behavior,
    and payment value to identify customers who may need
    re-engagement.
    """
)

st.info(
    "This dashboard uses historical inactivity as a churn proxy. "
    "It does not predict confirmed future churn."
)

st.divider()


# ==========================================
# LOAD CUSTOMER DATA
# ==========================================

@st.cache_data(ttl=300)
def load_churn_data():

    connection = get_connection()

    if connection is None:
        raise ConnectionError("MySQL connection failed.")

    query = """
        SELECT
            c.customer_unique_id,
            COUNT(DISTINCT o.order_id) AS total_orders,
            MAX(o.order_purchase_timestamp) AS last_purchase_date,
            MIN(o.order_purchase_timestamp) AS first_purchase_date,
            SUM(
                COALESCE(payment_by_order.order_payment_total, 0)
            ) AS total_payment_value

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        LEFT JOIN (
            SELECT
                order_id,
                SUM(payment_value) AS order_payment_total
            FROM order_payments
            GROUP BY order_id
        ) payment_by_order
            ON o.order_id = payment_by_order.order_id

        WHERE
            c.customer_unique_id IS NOT NULL
            AND o.order_status = 'delivered'
            AND o.order_purchase_timestamp IS NOT NULL

        GROUP BY c.customer_unique_id
    """

    try:
        df = pd.read_sql(query, connection)

    finally:
        connection.close()

    return df


# ==========================================
# FETCH DATA
# ==========================================

try:

    df = load_churn_data()

except Exception as error:

    st.error(
        f"Unable to load Churn Intelligence data: {error}"
    )

    st.stop()


if df.empty:

    st.warning("No delivered customer purchase records found.")

    st.stop()


# ==========================================
# DATA CLEANING
# ==========================================

df["last_purchase_date"] = pd.to_datetime(
    df["last_purchase_date"],
    errors="coerce"
)

df["first_purchase_date"] = pd.to_datetime(
    df["first_purchase_date"],
    errors="coerce"
)

df["total_orders"] = pd.to_numeric(
    df["total_orders"],
    errors="coerce"
).fillna(0)

df["total_payment_value"] = pd.to_numeric(
    df["total_payment_value"],
    errors="coerce"
).fillna(0)

df = df.dropna(
    subset=["customer_unique_id", "last_purchase_date"]
)

df = df.drop_duplicates(
    subset=["customer_unique_id"]
)


# ==========================================
# REFERENCE DATE
# ==========================================

reference_date = df["last_purchase_date"].max()

df["days_since_last_purchase"] = (
    reference_date - df["last_purchase_date"]
).dt.days


# ==========================================
# INACTIVITY SEGMENTATION
# ==========================================

def classify_inactivity(days):

    if days < 90:
        return "Low Inactivity"

    elif days < 180:
        return "Medium Inactivity"

    else:
        return "High Inactivity"


df["inactivity_segment"] = (
    df["days_since_last_purchase"]
    .apply(classify_inactivity)
)


# ==========================================
# CUSTOMER TYPE
# ==========================================

df["purchase_type"] = df["total_orders"].apply(
    lambda orders:
    "Repeat Customer"
    if orders > 1
    else "Single-Purchase Customer"
)


# ==========================================
# FILTERS
# ==========================================

st.subheader("Customer Filters")

col1, col2 = st.columns(2)

with col1:

    selected_segment = st.selectbox(
        "Inactivity Segment",
        [
            "All Segments",
            "Low Inactivity",
            "Medium Inactivity",
            "High Inactivity"
        ]
    )

with col2:

    selected_purchase_type = st.selectbox(
        "Purchase Type",
        [
            "All Customers",
            "Repeat Customer",
            "Single-Purchase Customer"
        ]
    )


filtered_df = df.copy()

if selected_segment != "All Segments":

    filtered_df = filtered_df[
        filtered_df["inactivity_segment"] == selected_segment
    ]


if selected_purchase_type != "All Customers":

    filtered_df = filtered_df[
        filtered_df["purchase_type"] == selected_purchase_type
    ]


if filtered_df.empty:

    st.warning("No customers match the selected filters.")

    st.stop()


st.divider()


# ==========================================
# KPI OVERVIEW
# ==========================================

st.subheader("Churn Risk Overview")

total_customers = len(filtered_df)

low_count = (
    filtered_df["inactivity_segment"] == "Low Inactivity"
).sum()

medium_count = (
    filtered_df["inactivity_segment"] == "Medium Inactivity"
).sum()

high_count = (
    filtered_df["inactivity_segment"] == "High Inactivity"
).sum()

high_percentage = (
    high_count / total_customers * 100
    if total_customers else 0
)

total_payment = filtered_df[
    "total_payment_value"
].sum()


kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Customers Analyzed",
    f"{total_customers:,}"
)

kpi2.metric(
    "Low Inactivity",
    f"{low_count:,}"
)

kpi3.metric(
    "High Inactivity",
    f"{high_count:,}"
)

kpi4.metric(
    "High Inactivity Share",
    f"{high_percentage:.2f}%"
)


st.caption(
    f"Historical payment value of filtered customers: "
    f"R$ {total_payment:,.2f}"
)

st.caption(
    f"Reference date: {reference_date.strftime('%d %B %Y')}"
)

st.divider()


# ==========================================
# INACTIVITY SEGMENT DISTRIBUTION
# ==========================================

st.subheader("Customer Inactivity Distribution")

segment_order = [
    "Low Inactivity",
    "Medium Inactivity",
    "High Inactivity"
]

segment_summary = (
    filtered_df.groupby("inactivity_segment")
    .size()
    .reindex(segment_order, fill_value=0)
    .reset_index(name="customers")
)

fig_segment = px.pie(
    segment_summary,
    names="inactivity_segment",
    values="customers",
    hole=0.5,
    title="Customers by Inactivity Segment"
)

fig_segment.update_layout(
    template="plotly_dark"
)

st.plotly_chart(
    fig_segment,
    use_container_width=True
)

st.divider()


# ==========================================
# INACTIVITY DISTRIBUTION
# ==========================================

st.subheader("Days Since Last Delivered Purchase")

fig_days = px.histogram(
    filtered_df,
    x="days_since_last_purchase",
    nbins=30,
    title="Customer Inactivity Distribution",
    labels={
        "days_since_last_purchase": "Days Since Last Purchase",
        "count": "Number of Customers"
    }
)

fig_days.update_layout(
    template="plotly_dark"
)

st.plotly_chart(
    fig_days,
    use_container_width=True
)

st.divider()


# ==========================================
# PAYMENT VALUE BY INACTIVITY SEGMENT
# ==========================================

st.subheader("Payment Value by Inactivity Segment")

payment_summary = (
    filtered_df.groupby("inactivity_segment")
    .agg(
        customers=("customer_unique_id", "nunique"),
        total_payment_value=("total_payment_value", "sum"),
        average_payment_value=("total_payment_value", "mean")
    )
    .reindex(segment_order)
    .reset_index()
)

fig_payment = px.bar(
    payment_summary,
    x="inactivity_segment",
    y="total_payment_value",
    color="inactivity_segment",
    title="Historical Payment Value by Segment",
    labels={
        "inactivity_segment": "Inactivity Segment",
        "total_payment_value": "Payment Value (R$)"
    },
    text_auto=".2s"
)

fig_payment.update_layout(
    template="plotly_dark",
    showlegend=False
)

st.plotly_chart(
    fig_payment,
    use_container_width=True
)

st.divider()


# ==========================================
# CUSTOMER PURCHASE BEHAVIOR
# ==========================================

st.subheader("Customer Purchase Behavior")

purchase_summary = (
    filtered_df.groupby("purchase_type")
    .size()
    .reset_index(name="customers")
)

fig_purchase = px.bar(
    purchase_summary,
    x="purchase_type",
    y="customers",
    color="purchase_type",
    title="Repeat vs Single-Purchase Customers",
    labels={
        "purchase_type": "Purchase Type",
        "customers": "Customers"
    },
    text="customers"
)

fig_purchase.update_layout(
    template="plotly_dark",
    showlegend=False
)

st.plotly_chart(
    fig_purchase,
    use_container_width=True
)

st.divider()


# ==========================================
# HIGH INACTIVITY CUSTOMER RECORDS
# ==========================================

st.subheader("Customer Inactivity Records")

display_df = filtered_df[
    [
        "customer_unique_id",
        "total_orders",
        "total_payment_value",
        "last_purchase_date",
        "days_since_last_purchase",
        "inactivity_segment",
        "purchase_type"
    ]
].copy()

display_df = display_df.sort_values(
    "days_since_last_purchase",
    ascending=False
)

display_df = display_df.rename(
    columns={
        "customer_unique_id": "Customer ID",
        "total_orders": "Total Delivered Orders",
        "total_payment_value": "Historical Payment Value (R$)",
        "last_purchase_date": "Last Delivered Purchase",
        "days_since_last_purchase": "Days Inactive",
        "inactivity_segment": "Inactivity Segment",
        "purchase_type": "Purchase Type"
    }
)

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# DOWNLOAD REPORT
# ==========================================

csv_data = display_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Churn Intelligence Report",
    data=csv_data,
    file_name="olist_churn_intelligence.csv",
    mime="text/csv"
)


# ==========================================
# BUSINESS RECOMMENDATIONS
# ==========================================

st.divider()

st.header("Business Recommendations")

st.markdown(
    """
    **Low Inactivity**
    - Monitor recent customer purchasing activity.
    - Maintain a positive customer experience.

    **Medium Inactivity**
    - Investigate reasons for reduced purchasing frequency.
    - Consider relevant customer engagement campaigns.

    **High Inactivity**
    - Review historical customer payment value.
    - Prioritize appropriate re-engagement research.
    - Evaluate customer feedback and service experience.
    """
)

st.warning(
    "Inactivity segments are historical indicators, not confirmed churn "
    "labels or machine-learning predictions. The reference date is the "
    "latest delivered purchase date in the dataset, not today's date."
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Olist E-Commerce Customer Intelligence Platform | "
    "Churn Intelligence"
)

st.success(
    "Churn Intelligence page loaded successfully!"
)

