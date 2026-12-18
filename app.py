import streamlit as st

st.set_page_config(
    page_title="Olist E-Commerce Intelligence",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Olist E-Commerce Intelligence Dashboard")

st.markdown("""
### Welcome to the Olist Business Analytics Platform

An interactive platform for exploring e-commerce sales,
customer behavior, customer segmentation and retention.
""")

st.divider()

st.subheader("Project Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("**Data Analysis**\n\nPython & Pandas")

with col2:
    st.info("**Database**\n\nMySQL")

with col3:
    st.info("**Visualization**\n\nStreamlit & Plotly")

st.divider()

st.subheader("Dashboard Modules")

st.markdown("""
- Executive Overview
- Customer Value
- Customer Retention
- Recommendations
- Churn Intelligence
""")

st.success("Olist dashboard is ready!")
