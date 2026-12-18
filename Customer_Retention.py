
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Customer Retention | Olist",
    page_icon="🔄",
    layout="wide"
)


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("🔄 Customer Retention Analysis")

st.markdown(
    "Analyze repeat purchases, customer loyalty, "
    "and customer retention patterns."
)

st.divider()


# ==========================================
# LOAD DATA
# ==========================================

@st.cache_data(ttl=300)
def load_retention_data():

    connection = get_connection()

    if connection is None:
        raise ConnectionError("MySQL connection failed.")

    try:

        query = """
            SELECT
                c.customer_unique_id,
                o.order_id,
                o.order_purchase_timestamp,
                o.order_status
            FROM customers c
            INNER JOIN orders o
                ON c.customer_id = o.customer_id
            WHERE
                c.customer_unique_id IS NOT NULL
                AND o.order_purchase_timestamp IS NOT NULL
        """

        df = pd.read_sql(query, connection)

    finally:
        connection.close()

    return df


try:

    df = load_retention_data()

except Exception as error:

    st.error(f"Unable to load retention data: {error}")
    st.stop()


if df.empty:

    st.warning("No customer retention data found.")
    st.stop()


# ==========================================
# DATA PREPARATION
# ==========================================

df["order_purchase_timestamp"] = pd.to_datetime(
    df["order_purchase_timestamp"],
    errors="coerce"
)

df = df.dropna(
    subset=[
        "customer_unique_id",
        "order_id",
        "order_purchase_timestamp"
    ]
)

df = df.drop_duplicates(
    subset=["customer_unique_id", "order_id"]
)


# ==========================================
# CUSTOMER PURCHASE SUMMARY
# ==========================================

customer_summary = (
    df.groupby("customer_unique_id")
    .agg(
        total_orders=("order_id", "nunique"),
        first_purchase=("order_purchase_timestamp", "min"),
        last_purchase=("order_purchase_timestamp", "max")
    )
    .reset_index()
)


total_customers = len(customer_summary)

repeat_customers = int(
    (customer_summary["total_orders"] > 1).sum()
)

single_purchase_customers = int(
    (customer_summary["total_orders"] == 1).sum()
)

repeat_rate = (
    repeat_customers / total_customers * 100
    if total_customers else 0
)


# ==========================================
# KPI CARDS
# ==========================================

st.subheader("Customer Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Unique Customers",
    f"{total_customers:,}"
)

col2.metric(
    "Repeat Customers",
    f"{repeat_customers:,}"
)

col3.metric(
    "Single-Purchase Customers",
    f"{single_purchase_customers:,}"
)

col4.metric(
    "Repeat Customer Rate",
    f"{repeat_rate:.2f}%"
)


st.divider()


# ==========================================
# REPEAT VS SINGLE PURCHASE
# ==========================================

st.subheader("Repeat vs Single-Purchase Customers")


purchase_distribution = pd.DataFrame({
    "Customer Type": [
        "Repeat Customers",
        "Single-Purchase Customers"
    ],
    "Customers": [
        repeat_customers,
        single_purchase_customers
    ]
})


fig_purchase = px.pie(
    purchase_distribution,
    names="Customer Type",
    values="Customers",
    hole=0.5,
    title="Customer Purchase Behavior"
)


fig_purchase.update_layout(
    template="plotly_dark"
)


st.plotly_chart(
    fig_purchase,
    use_container_width=True
)


st.divider()


# ==========================================
# PURCHASE FREQUENCY
# ==========================================

st.subheader("Purchase Frequency Distribution")


frequency_df = (
    customer_summary.groupby("total_orders")
    .size()
    .reset_index(name="customers")
    .sort_values("total_orders")
)


fig_frequency = px.bar(
    frequency_df,
    x="total_orders",
    y="customers",
    title="Number of Customers by Purchase Count",
    labels={
        "total_orders": "Number of Orders",
        "customers": "Number of Customers"
    },
    text="customers"
)


fig_frequency.update_layout(
    template="plotly_dark"
)


st.plotly_chart(
    fig_frequency,
    use_container_width=True
)


st.divider()


# ==========================================
# MONTHLY CUSTOMER ACQUISITION
# ==========================================

st.subheader("Monthly Customer Acquisition")


customer_summary["cohort_month"] = (
    customer_summary["first_purchase"]
    .dt.to_period("M")
    .astype(str)
)


monthly_acquisition = (
    customer_summary.groupby("cohort_month")
    .size()
    .reset_index(name="new_customers")
)


fig_acquisition = px.line(
    monthly_acquisition,
    x="cohort_month",
    y="new_customers",
    markers=True,
    title="New Customers by First Purchase Month",
    labels={
        "cohort_month": "First Purchase Month",
        "new_customers": "New Customers"
    }
)


fig_acquisition.update_layout(
    template="plotly_dark",
    xaxis_title="Month",
    yaxis_title="New Customers"
)


st.plotly_chart(
    fig_acquisition,
    use_container_width=True
)


st.divider()


# ==========================================
# COHORT RETENTION ANALYSIS
# ==========================================

st.subheader("Monthly Cohort Retention Analysis")


cohort_df = df.copy()


cohort_df["order_month"] = (
    cohort_df["order_purchase_timestamp"]
    .dt.to_period("M")
)


cohort_df["cohort_month"] = (
    cohort_df.groupby("customer_unique_id")[
        "order_month"
    ].transform("min")
)


cohort_df["cohort_index"] = (
    (cohort_df["order_month"].dt.year -
     cohort_df["cohort_month"].dt.year) * 12
    +
    (cohort_df["order_month"].dt.month -
     cohort_df["cohort_month"].dt.month)
)


cohort_counts = (
    cohort_df.groupby(
        ["cohort_month", "cohort_index"]
    )["customer_unique_id"]
    .nunique()
    .reset_index(name="customers")
)


cohort_pivot = cohort_counts.pivot(
    index="cohort_month",
    columns="cohort_index",
    values="customers"
)


cohort_sizes = cohort_pivot.iloc[:, 0]


cohort_retention = cohort_pivot.divide(
    cohort_sizes,
    axis=0
) * 100


cohort_retention.index = (
    cohort_retention.index.astype(str)
)


cohort_retention.columns = [
    f"Month {int(column)}"
    for column in cohort_retention.columns
]


fig_cohort = px.imshow(
    cohort_retention,
    text_auto=".1f",
    aspect="auto",
    color_continuous_scale="Blues",
    title="Customer Cohort Retention (%)",
    labels={
        "x": "Months Since First Purchase",
        "y": "Customer Acquisition Cohort",
        "color": "Retention (%)"
    }
)


st.plotly_chart(
    fig_cohort,
    use_container_width=True
)


st.caption(
    "Cohort retention is based on customers making another recorded "
    "purchase in a subsequent calendar month. It includes all order "
    "statuses, so it measures recorded purchasing activity rather "
    "than confirmed successful deliveries."
)


st.divider()


# ==========================================
# CUSTOMER RETENTION RECORDS
# ==========================================

st.subheader("Customer Purchase Records")


display_df = customer_summary.copy()


display_df = display_df.rename(
    columns={
        "customer_unique_id": "Customer ID",
        "total_orders": "Total Orders",
        "first_purchase": "First Purchase",
        "last_purchase": "Last Purchase"
    }
)


display_df["Customer Type"] = display_df[
    "Total Orders"
].apply(
    lambda x: (
        "Repeat Customer"
        if x > 1
        else "Single-Purchase Customer"
    )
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
    label="Download Customer Retention Report",
    data=csv_data,
    file_name="olist_customer_retention.csv",
    mime="text/csv"
)


st.success(
    "Customer Retention Analysis loaded successfully!"
)
