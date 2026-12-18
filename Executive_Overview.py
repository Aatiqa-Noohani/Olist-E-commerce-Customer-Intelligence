
import streamlit as st
import pandas as pd
import plotly.express as px

from db_connection import get_connection


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Executive Overview | Olist",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("📊 Executive Overview")

st.markdown(
    "Monitor Olist's overall e-commerce business performance."
)

st.divider()


# ==========================================
# HELPER FUNCTION
# ==========================================

def get_metric(cursor, query):

    cursor.execute(query)
    result = cursor.fetchone()

    return result[0] if result and result[0] is not None else 0


# ==========================================
# MYSQL DATABASE CONNECTION
# ==========================================

connection = None
cursor = None

try:

    connection = get_connection()

    if connection is None:
        st.error("Unable to connect to MySQL database.")
        st.stop()

    cursor = connection.cursor()


    # ======================================
    # 1. TOTAL ORDERS
    # ======================================

    total_orders = get_metric(
        cursor,
        """
        SELECT COUNT(DISTINCT order_id)
        FROM orders
        """
    )


    # ======================================
    # 2. TOTAL PAYMENT VALUE
    # ======================================

    total_payment = get_metric(
        cursor,
        """
        SELECT SUM(payment_value)
        FROM order_payments
        """
    )


    # ======================================
    # 3. UNIQUE CUSTOMERS
    # ======================================

    total_customers = get_metric(
        cursor,
        """
        SELECT COUNT(DISTINCT customer_unique_id)
        FROM customers
        """
    )


    # ======================================
    # 4. AVERAGE ORDER VALUE
    # ======================================

    average_order_value = (
        total_payment / total_orders
        if total_orders else 0
    )


    # ======================================
    # DISPLAY BUSINESS KPI CARDS
    # ======================================

    st.subheader("Business Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Orders", f"{total_orders:,}")

    col2.metric(
        "Total Payment Value",
        f"R$ {total_payment / 1_000_000:.2f}M"
    )

    col3.metric("Unique Customers", f"{total_customers:,}")

    col4.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

    st.caption(
        f"Exact Total Payment Value: R$ {total_payment:,.2f}"
    )

    st.divider()


    # ======================================
    # 5. MONTHLY PAYMENT VALUE TREND
    # ======================================

    st.subheader("Monthly Payment Value Trend")

    monthly_query = """
        SELECT
            DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS order_month,
            SUM(p.payment_value) AS monthly_payment_value
        FROM orders o
        INNER JOIN order_payments p
            ON o.order_id = p.order_id
        WHERE o.order_purchase_timestamp < '2018-09-01'
        GROUP BY DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
        ORDER BY order_month
    """

    cursor.execute(monthly_query)

    monthly_data = cursor.fetchall()

    monthly_df = pd.DataFrame(
        monthly_data,
        columns=["Month", "Payment Value"]
    )

    monthly_df["Payment Value"] = pd.to_numeric(
        monthly_df["Payment Value"]
    )

    fig_monthly = px.line(
        monthly_df,
        x="Month",
        y="Payment Value",
        title="Monthly Payment Value",
        markers=True,
        labels={
            "Month": "Order Month",
            "Payment Value": "Payment Value (R$)"
        }
    )

    fig_monthly.update_layout(
        template="plotly_dark",
        hovermode="x unified",
        xaxis_title="Order Month",
        yaxis_title="Payment Value (R$)"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True,
        key="monthly_payment_value_chart"
    )

    st.caption(
        "The monthly trend ends in August 2018. "
        "September and October 2018 are excluded because "
        "they are incomplete months in this dataset."
    )

    st.divider()


    # ======================================
    # 6. ORDER STATUS DISTRIBUTION
    # ======================================

    st.subheader("Order Status Distribution")

    status_query = """
        SELECT
            order_status,
            COUNT(DISTINCT order_id) AS total_orders
        FROM orders
        GROUP BY order_status
        ORDER BY total_orders DESC
    """

    cursor.execute(status_query)

    status_data = cursor.fetchall()

    status_df = pd.DataFrame(
        status_data,
        columns=["Order Status", "Total Orders"]
    )

    fig_status = px.pie(
        status_df,
        names="Order Status",
        values="Total Orders",
        hole=0.5,
        title="Order Status Breakdown"
    )

    fig_status.update_traces(
        textinfo="percent+label",
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Orders: %{value:,}<br>"
            "Percentage: %{percent}"
            "<extra></extra>"
        )
    )

    fig_status.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig_status,
        use_container_width=True,
        key="order_status_distribution_chart"
    )

    st.divider()


    # ======================================
    # 7. CUSTOMER OVERVIEW
    # ======================================

    st.subheader("Customer Overview")

    customer_query = """
        SELECT
            COUNT(*) AS total_unique_customers,
            SUM(order_count > 1) AS repeat_customers,
            SUM(order_count = 1) AS single_purchase_customers,
            ROUND(
                SUM(order_count > 1) * 100.0 / COUNT(*),
                2
            ) AS repeat_customer_rate
        FROM (
            SELECT
                c.customer_unique_id,
                COUNT(DISTINCT o.order_id) AS order_count
            FROM customers c
            LEFT JOIN orders o
                ON c.customer_id = o.customer_id
            WHERE c.customer_unique_id IS NOT NULL
            GROUP BY c.customer_unique_id
        ) AS customer_behavior
    """

    cursor.execute(customer_query)

    customer_metrics = cursor.fetchone()

    total_unique = customer_metrics[0] or 0
    repeat_customers = customer_metrics[1] or 0
    single_customers = customer_metrics[2] or 0
    repeat_rate = customer_metrics[3] or 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Unique Customers", f"{total_unique:,}")
    col2.metric("Repeat Customers", f"{repeat_customers:,}")
    col3.metric(
        "Single-Purchase Customers",
        f"{single_customers:,}"
    )
    col4.metric("Repeat Customer Rate", f"{repeat_rate:.2f}%")

    st.divider()


    # ======================================
    # 8. CUSTOMER GEOGRAPHY
    # ======================================

    st.subheader("Customer Distribution by State")

    state_query = """
        SELECT
            customer_state,
            COUNT(DISTINCT customer_unique_id) AS total_customers
        FROM customers
        WHERE customer_unique_id IS NOT NULL
        GROUP BY customer_state
        ORDER BY total_customers DESC
        LIMIT 10
    """

    cursor.execute(state_query)

    state_data = cursor.fetchall()

    state_df = pd.DataFrame(
        state_data,
        columns=["State", "Customers"]
    )

    fig_customer_state = px.bar(
        state_df,
        x="State",
        y="Customers",
        title="Top 10 States by Unique Customers",
        text="Customers"
    )

    fig_customer_state.update_layout(
        template="plotly_dark",
        xaxis_title="Customer State",
        yaxis_title="Number of Unique Customers"
    )

    fig_customer_state.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig_customer_state,
        use_container_width=True,
        key="customer_state_distribution"
    )


    # ======================================
    # SUCCESS MESSAGE
    # ======================================

    st.success("Executive Overview loaded successfully!")


except Exception as error:

    st.error(
        f"Unable to load dashboard data: {error}"
    )


finally:

    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()


