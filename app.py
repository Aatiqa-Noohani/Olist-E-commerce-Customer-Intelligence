
import streamlit as st

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Olist Customer Intelligence",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------
# REGISTER DASHBOARD PAGES
# -----------------------------------

executive_page = st.Page(
    "pages/Executive_Overview.py",
    title="Executive Overview",
    icon="📊"
)

customer_value_page = st.Page(
    "pages/customers_value.py",
    title="Customer Value",
    icon="👥"
)

retention_page = st.Page(
    "pages/Customer_Retention.py",
    title="Customer Retention",
    icon="🔄"
)

recommendations_page = st.Page(
    "pages/Recommendations.py",
    title="Recommendations",
    icon="💡"
)

churn_page = st.Page(
    "pages/Churn_Intelligence.py",
    title="Churn Intelligence",
    icon="🤖"
)

# -----------------------------------
# CUSTOM DESIGN
# -----------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #F8FAFC;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #172554, #312E81);
    padding: 22px;
    border-radius: 12px;
    border: 1px solid #3730A3;
    min-height: 120px;
}

.metric-card h3 {
    color: white;
}

.metric-card p {
    color: #CBD5E1;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# HOMEPAGE
# -----------------------------------

def home_page():

    with st.sidebar:
        st.title("🛒 OLIST")
        st.caption("Customer Intelligence Platform")
        st.divider()

        st.markdown("### Technology Stack")
        st.caption("🐍 Python")
        st.caption("🗄️ MySQL")
        st.caption("📊 Streamlit")
        st.caption("📈 Plotly")

    st.markdown(
        '<div class="main-title">Olist E-commerce Intelligence</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Customer Analytics | Revenue Intelligence | '
        'Retention | Business Insights'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Welcome to your Business Intelligence Platform")

    st.write(
        "Explore Olist e-commerce data through "
        "interactive dashboards and actionable business insights."
    )

    st.markdown("### Dashboard Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="metric-card">
            <h3>📊 Executive Overview</h3>
            <p>Business performance, revenue and order KPIs.</p>
        </div>
        """, unsafe_allow_html=True)

        st.page_link(
            executive_page,
            label="Open Executive Overview →",
            use_container_width=True
        )

        st.write("")

        st.markdown("""
        <div class="metric-card">
            <h3>👥 Customer Value</h3>
            <p>Customer segmentation, RFM and purchase behaviour.</p>
        </div>
        """, unsafe_allow_html=True)

        st.page_link(
            customer_value_page,
            label="Open Customer Value →",
            use_container_width=True
        )

        st.write("")

        st.markdown("""
        <div class="metric-card">
            <h3>🔄 Customer Retention</h3>
            <p>Repeat purchases and customer cohort analysis.</p>
        </div>
        """, unsafe_allow_html=True)

        st.page_link(
            retention_page,
            label="Open Customer Retention →",
            use_container_width=True
        )

    with col2:

        st.markdown("""
        <div class="metric-card">
            <h3>💡 Recommendations</h3>
            <p>Business opportunities and data-driven actions.</p>
        </div>
        """, unsafe_allow_html=True)

        st.page_link(
            recommendations_page,
            label="Open Recommendations →",
            use_container_width=True
        )

        st.write("")

        st.markdown("""
        <div class="metric-card">
            <h3>🤖 Churn Intelligence</h3>
            <p>Customer inactivity and potential retention risks.</p>
        </div>
        """, unsafe_allow_html=True)

        st.page_link(
            churn_page,
            label="Open Churn Intelligence →",
            use_container_width=True
        )

    st.divider()

    st.caption(
        "Olist Customer Intelligence | "
        "Python • MySQL • Streamlit"
    )


# -----------------------------------
# STREAMLIT NAVIGATION
# -----------------------------------

home = st.Page(
    home_page,
    title="Home",
    icon="🏠",
    default=True
)

navigation = st.navigation([
    home,
    executive_page,
    customer_value_page,
    retention_page,
    recommendations_page,
    churn_page
])

navigation.run()
