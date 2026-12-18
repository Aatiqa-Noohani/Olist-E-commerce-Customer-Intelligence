
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection


# ==========================================
# PAGE HEADER
# ==========================================

st.title("Customer Value Analysis")

st.markdown(
    "Understand how much customers spend, how frequently they purchase, "
    "and which customer groups contribute the most payment value."
)

st.caption(
    "Customer value is based on historical order payment records. "
    "It is not profit or a forecast of future customer lifetime value."
)

st.divider()


# ==========================================
# LOAD CUSTOMER-LEVEL DATA
# ==========================================

@st.cache_data(ttl=300)
def load_customer_value_data():

    connection = get_connection()

    if connection is None:
        raise ConnectionError(
            "Could not connect to the olist_business_analysis database."
        )

    query = """
        SELECT
            c.customer_unique_id,
            COUNT(DISTINCT o.order_id) AS total_orders,
            SUM(
                COALESCE(payment_by_order.order_payment_value, 0)
            ) AS total_payment_value,
            AVG(
                COALESCE(payment_by_order.order_payment_value, 0)
            ) AS average_order_payment,
            MIN(o.order_purchase_timestamp) AS first_purchase_date,
            MAX(o.order_purchase_timestamp) AS last_purchase_date

        FROM customers c

        INNER JOIN orders o
            ON c.customer_id = o.customer_id

        LEFT JOIN (
            SELECT
                order_id,
                SUM(payment_value) AS order_payment_value
            FROM order_payments
            GROUP BY order_id
        ) payment_by_order
            ON o.order_id = payment_by_order.order_id

        WHERE
            c.customer_unique_id IS NOT NULL
            AND o.order_purchase_timestamp IS NOT NULL

        GROUP BY c.customer_unique_id
    """

    try:
        customer_df = pd.read_sql(query, connection)

    finally:
        connection.close()

    return customer_df


# ==========================================
# FETCH DATA
# ==========================================

try:

    df = load_customer_value_data()

except Exception as error:

    st.error(f"Unable to load Customer Value data: {error}")
    st.stop()


if df.empty:

    st.warning("No customer value records were returned.")
    st.stop()


# ==========================================
# DATA CLEANING
# ==========================================

numeric_columns = [
    "total_orders",
    "total_payment_value",
    "average_order_payment",
]

for column in numeric_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    ).fillna(0)


for column in [
    "first_purchase_date",
    "last_purchase_date"
]:

    df[column] = pd.to_datetime(
        df[column],
        errors="coerce"
    )


df = df.dropna(subset=["customer_unique_id"])

df = df.drop_duplicates(
    subset=["customer_unique_id"]
)

df = df[df["total_orders"] > 0].copy()


if df.empty:

    st.warning("No valid customer records are available.")
    st.stop()


# ==========================================
# CUSTOMER VALUE SEGMENTATION
# ==========================================

segment_labels = [
    "Low Value",
    "Mid-Low Value",
    "Mid-High Value",
    "High Value"
]

ranked_spend = df["total_payment_value"].rank(
    method="first"
)

try:

    df["customer_value_segment"] = pd.qcut(
        ranked_spend,
        q=4,
        labels=segment_labels
    )

except ValueError:

    df["customer_value_segment"] = "Customer Value"


def format_brl(value):

    return f"R$ {value:,.2f}"


# ==========================================
# CUSTOMER FILTERS
# ==========================================

st.subheader("Customer Filters")

filter_col1, filter_col2 = st.columns(2)


with filter_col1:

    purchase_filter = st.selectbox(
        "Purchase Frequency",
        [
            "All Customers",
            "Single-Purchase Customers",
            "Repeat Customers"
        ]
    )


with filter_col2:

    segment_options = [
        "All Value Segments"
    ] + segment_labels

    selected_segment = st.selectbox(
        "Customer Value Segment",
        segment_options
    )


filtered_df = df.copy()


if purchase_filter == "Single-Purchase Customers":

    filtered_df = filtered_df[
        filtered_df["total_orders"] == 1
    ]


elif purchase_filter == "Repeat Customers":

    filtered_df = filtered_df[
        filtered_df["total_orders"] > 1
    ]


if selected_segment != "All Value Segments":

    filtered_df = filtered_df[
        filtered_df["customer_value_segment"].astype(str)
        == selected_segment
    ]


if filtered_df.empty:

    st.info("No customers match the selected filters.")
    st.stop()


st.divider()


# ==========================================
# CUSTOMER VALUE KPIs
# ==========================================

st.subheader("Customer Value Overview")

total_customers = len(filtered_df)

total_payment_value = (
    filtered_df["total_payment_value"].sum()
)

average_customer_spend = (
    filtered_df["total_payment_value"].mean()
)

average_orders_per_customer = (
    filtered_df["total_orders"].mean()
)

repeat_customer_count = int(
    (filtered_df["total_orders"] > 1).sum()
)


kpi1, kpi2, kpi3, kpi4 = st.columns(4)

kpi1.metric(
    "Customers",
    f"{total_customers:,}"
)

kpi2.metric(
    "Total Payment Value",
    format_brl(total_payment_value)
)

kpi3.metric(
    "Average Spend / Customer",
    format_brl(average_customer_spend)
)

kpi4.metric(
    "Average Orders / Customer",
    f"{average_orders_per_customer:.2f}"
)


st.caption(
    f"Repeat customers in the filtered view: {repeat_customer_count:,}. "
    "Payment value should not be interpreted as profit."
)

st.divider()


# ==========================================
# CUSTOMER VALUE SEGMENT DISTRIBUTION
# ==========================================

st.subheader("Customer Value Segment Distribution")


segment_summary = (
    filtered_df.groupby(
        "customer_value_segment",
        observed=False
    )
    .agg(
        customers=("customer_unique_id", "nunique"),
        payment_value=("total_payment_value", "sum"),
        average_spend=("total_payment_value", "mean")
    )
    .reset_index()
)


segment_summary["customer_value_segment"] = (
    segment_summary["customer_value_segment"].astype(str)
)


chart_col1, chart_col2 = st.columns(2)


with chart_col1:

    segment_count_chart = px.bar(
        segment_summary,
        x="customer_value_segment",
        y="customers",
        title="Customers by Value Segment",
        labels={
            "customer_value_segment": "Customer Value Segment",
            "customers": "Number of Customers"
        },
        text="customers"
    )

    st.plotly_chart(
        segment_count_chart,
        use_container_width=True
    )


with chart_col2:

    segment_payment_chart = px.bar(
        segment_summary,
        x="customer_value_segment",
        y="payment_value",
        title="Payment Value by Customer Segment",
        labels={
            "customer_value_segment": "Customer Value Segment",
            "payment_value": "Payment Value (R$)"
        },
        text_auto=".2s"
    )

    st.plotly_chart(
        segment_payment_chart,
        use_container_width=True
    )


st.divider()


# ==========================================
# CUSTOMER PURCHASE FREQUENCY
# ==========================================

st.subheader("Customer Purchase Frequency")


frequency_df = (
    filtered_df.groupby("total_orders")
    .size()
    .reset_index(name="customers")
    .sort_values("total_orders")
)


frequency_chart = px.bar(
    frequency_df,
    x="total_orders",
    y="customers",
    title="Number of Customers by Order Count",
    labels={
        "total_orders": "Orders per Customer",
        "customers": "Number of Customers"
    },
    text="customers"
)


st.plotly_chart(
    frequency_chart,
    use_container_width=True
)


st.divider()


# ==========================================
# TOP 10 CUSTOMERS
# ==========================================

st.subheader("Top 10 Customers by Historical Payment Value")


top_customers = (
    filtered_df.sort_values(
        "total_payment_value",
        ascending=False
    )
    .head(10)
    .copy()
)


top_chart = px.bar(
    top_customers.sort_values("total_payment_value"),
    x="total_payment_value",
    y="customer_unique_id",
    orientation="h",
    title="Top 10 Customers by Payment Value",
    labels={
        "total_payment_value": "Total Payment Value (R$)",
        "customer_unique_id": "Customer ID"
    },
    hover_data={
        "total_orders": True
    }
)


st.plotly_chart(
    top_chart,
    use_container_width=True
)


display_top_customers = top_customers[
    [
        "customer_unique_id",
        "total_orders",
        "total_payment_value",
        "average_order_payment",
        "customer_value_segment"
    ]
].copy()


display_top_customers = display_top_customers.rename(
    columns={
        "customer_unique_id": "Customer ID",
        "total_orders": "Total Orders",
        "total_payment_value": "Total Payment Value (R$)",
        "average_order_payment": "Average Order Payment (R$)",
        "customer_value_segment": "Value Segment"
    }
)


st.dataframe(
    display_top_customers,
    use_container_width=True,
    hide_index=True
)


st.divider()


# ==========================================
# CUSTOMER VALUE RECORDS
# ==========================================

with st.expander("View Customer Value Records"):

    display_df = filtered_df[
        [
            "customer_unique_id",
            "total_orders",
            "total_payment_value",
            "average_order_payment",
            "first_purchase_date",
            "last_purchase_date",
            "customer_value_segment"
        ]
    ].copy()


    display_df = display_df.rename(
        columns={
            "customer_unique_id": "Customer ID",
            "total_orders": "Total Orders",
            "total_payment_value": "Total Payment Value (R$)",
            "average_order_payment": "Average Order Payment (R$)",
            "first_purchase_date": "First Purchase Date",
            "last_purchase_date": "Last Purchase Date",
            "customer_value_segment": "Value Segment"
        }
    )


    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# METHODOLOGY
# ==========================================

st.caption(
    "Methodology: one row per customer_unique_id. Payments are first "
    "aggregated at order level to prevent multiple payment-installment "
    "rows from inflating order counts or average order payment. "
    "Value segments are relative quartiles within the dataset, "
    "not fixed business thresholds."
)
