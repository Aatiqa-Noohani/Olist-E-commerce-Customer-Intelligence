# 🛒 Olist E-Commerce Customer Intelligence

### End-to-End Data Analytics | Python | SQL | MySQL | Power BI | Streamlit

An end-to-end e-commerce analytics project focused on customer behavior, sales performance, revenue intelligence, customer retention, and product analysis using the Brazilian E-Commerce Public Dataset by Olist.

---

## 📌 Project Overview

The Olist E-Commerce Customer Intelligence Platform transforms raw e-commerce data into meaningful business insights.

The project uses Python for data cleaning and analysis, MySQL for database management and SQL analysis, Power BI for business intelligence, and Streamlit for an interactive analytical application.

The objective is to help businesses understand customer purchasing patterns, monitor revenue, identify product opportunities, and make data-driven decisions.

## 🎯 Business Objectives

- Analyze overall sales and revenue performance.
- Understand customer purchasing behavior.
- Identify repeat and single-purchase customers.
- Analyze customer retention patterns.
- Identify top-performing products and categories.
- Explore churn-related customer indicators.
- Generate actionable business recommendations.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Data cleaning and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| MySQL | Database management |
| SQL | Business analysis and queries |
| Power BI | Interactive dashboards |
| Streamlit | Web application |
| Git & GitHub | Version control |

## 📂 Dataset

**Dataset:** Brazilian E-Commerce Public Dataset by Olist.

The dataset contains information about orders, customers, products, sellers, payments, reviews, and geolocation.

### Main Tables

- Customers
- Orders
- Order Items
- Order Payments
- Order Reviews
- Products
- Sellers
- Geolocation
- Product Category Translation

## 📊 Data Overview

| Dataset | Records |
|---|---:|
| Customers | 99,441 |
| Orders | 99,441 |
| Order Items | 112,650 |
| Products | 32,951 |
| Geolocation (cleaned) | 738,332 |

## 🧹 Data Cleaning & Preparation

The project includes:

1. Loading and exploring datasets.
2. Checking missing values.
3. Identifying and removing duplicate records.
4. Cleaning geolocation data.
5. Preparing datasets for analysis.
6. Connecting related tables using MySQL.
7. Creating business-focused analytical queries.

## 📈 Key Business Insights

The following metrics are from the project's earlier analysis.

| Business Metric | Result |
|---|---:|
| Total Orders | 99,441 |
| Total Payment Value | R$16,008,872.12 |
| Unique Customers | 96,096 |
| Average Order Value | R$160.99 |
| Repeat Customers | 2,997 |
| Single-Purchase Customers | 93,099 |

### Customer Insights

- 93,099 customers made a single purchase.
- 2,997 customers made repeat purchases.
- Approximately 96.88% were single-purchase customers.
- Approximately 3.12% were repeat customers.

### Product Insights

- Highest-revenue category: `beleza_saude`.
- Highest sales-volume category: `cama_mesa_banho`.
- Highest average product price category: `pcs`.
- Top five products contributed approximately 39.74% of product revenue in the earlier analysis.

## 📊 Streamlit Dashboard

The Streamlit application contains five analytical modules.

### 1. Executive Overview
- Total orders and revenue.
- Unique customers.
- Average order value.
- Overall business performance.

### 2. Customer Value
- Customer purchasing behavior.
- Customer value analysis.
- Purchase frequency.
- Customer segmentation insights.

### 3. Customer Retention
- Repeat and single-purchase customers.
- Retention patterns.
- Customer purchasing behavior.
- Retention opportunities.

### 4. Recommendations
- Product performance.
- Category revenue.
- Sales volume analysis.
- Business recommendations.

### 5. Churn Intelligence
- Customer activity analysis.
- Churn-related indicators.
- Customer risk exploration.
- Retention-focused insights.

## 🔄 Project Workflow

```text
Raw E-Commerce Data
        |
        v
Data Exploration
        |
        v
Data Cleaning with Python
        |
        v
MySQL Database
        |
        v
SQL Business Analysis
        |
        v
Power BI Dashboards
        |
        v
Streamlit Application
        |
        v
Business Insights
```

## 📁 Project Structure

```text
Olist_Streamlit_New/
│
├── app.py
├── db_connection.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── pages/
│   ├── Executive_Overview.py
│   ├── customers_value.py
│   ├── Customer_Retention.py
│   ├── Recommendations.py
│   └── Churn_Intelligence.py
│
└── .streamlit/
    └── secrets.toml  # Local configuration only
```

## ⚙️ Installation & Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/Aatiqa-Noohani/Olist-Ecommerce-Customer-Intelligence.git
```

### Step 2: Open Project Folder

```bash
cd Olist-Ecommerce-Customer-Intelligence
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure MySQL

Create a local `.streamlit/secrets.toml` file:

```toml
[mysql]
host = "localhost"
user = "your_username"
password = "your_password"
database = "olist_business_analysis"
```

Replace the example values with your own local database credentials.

**Never upload your actual `secrets.toml` file to GitHub.**

### Step 6: Run Streamlit

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🚀 Future Improvements

- Advanced customer segmentation.
- Customer lifetime value analysis.
- More advanced predictive analytics.
- Improved dashboard filtering.
- Deployment of the Streamlit application.
- Additional business intelligence features.

## 👩‍💻 Author

**Aatiqa Noohani**

AI & Data Science | Data Analytics | Python | SQL | Power BI

- GitHub: https://github.com/Aatiqa-Noohani
- LinkedIn: https://www.linkedin.com/in/aatiqa-attaullah-2bb317318/

## 📌 Disclaimer

This project is developed for educational and portfolio purposes using publicly available e-commerce data. Business findings are based on the analyzed dataset and do not guarantee future business outcomes.
