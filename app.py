import streamlit as st
import pandas as pd

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="NeuralRetail AI Platform",
    layout="wide"
)

# ----------------------------
# CUSTOM CSS
# ----------------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}

h1, h2, h3 {
    color: white;
}

[data-testid="stMetricValue"] {
    color: #00d4ff;
    font-size: 28px;
}

section[data-testid="stSidebar"] {
    background-color: #161b22;
}

.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# TITLE
# ----------------------------
st.title("🛒 NeuralRetail AI Sales Intelligence Platform")
st.write("AI-Powered Retail Analytics Dashboard")

# ----------------------------
# SIDEBAR FILTERS
# ----------------------------
st.sidebar.title("Dashboard Filters")

region = st.sidebar.selectbox(
    "Region",
    ["All", "North", "South", "East", "West"]
)

category = st.sidebar.selectbox(
    "Product Category",
    ["All", "Electronics", "Fashion", "Groceries", "Home"]
)

segment = st.sidebar.selectbox(
    "Customer Segment",
    ["All", "Champions", "Loyal", "At Risk", "Hibernating"]
)

month = st.sidebar.selectbox(
    "Month",
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
)

# ----------------------------
# KPI CARDS
# ----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Revenue", "$125K", "+12%")
col2.metric("Customers", "2450", "+8%")
col3.metric("Retention", "91%", "+5%")
col4.metric("Forecast Accuracy", "92%", "+3%")

st.markdown("---")

# ----------------------------
# SALES TREND
# ----------------------------
st.header("📈 Sales Analysis")

sales = pd.DataFrame({
    "Month": ["Jan","Feb","Mar","Apr","May","Jun"],
    "Sales": [100,120,150,180,220,250]
})

st.subheader("Monthly Sales Trend")
st.line_chart(sales.set_index("Month"))

# ----------------------------
# REGIONAL REVENUE
# ----------------------------
st.header("🌍 Regional Revenue")

regional = pd.DataFrame({
    "Region":["North","South","East","West"],
    "Revenue":[35000,28000,22000,40000]
})

st.bar_chart(regional.set_index("Region"))

# ----------------------------
# TOP PRODUCTS
# ----------------------------
st.header("🏆 Top Selling Products")

products = pd.DataFrame({
    "Product":["Laptop","Mobile","TV","Shoes","Furniture"],
    "Sales":[850,760,520,480,350]
})

st.bar_chart(products.set_index("Product"))

# ----------------------------
# CUSTOMER SEGMENTATION
# ----------------------------
st.header("👥 Customer Segmentation")

segments = pd.DataFrame({
    "Segment":["Champions","Loyal","At Risk","Hibernating"],
    "Customers":[400,900,650,500]
})

st.bar_chart(segments.set_index("Segment"))

# ----------------------------
# DEMAND FORECASTING
# ----------------------------
st.header("🔮 Demand Forecasting")

forecast = pd.DataFrame({
    "Month":["Jul","Aug","Sep","Oct","Nov","Dec"],
    "Forecast":[270,300,330,360,400,430]
})

st.line_chart(forecast.set_index("Month"))

# ----------------------------
# CHURN PREDICTION
# ----------------------------
st.header("⚠️ Churn Risk Assessment")

churn = pd.DataFrame({
    "Customer ID":["C101","C102","C103","C104","C105"],
    "Risk Score":[91,88,84,80,77]
})

st.dataframe(churn)

# ----------------------------
# INVENTORY OPTIMIZATION
# ----------------------------
st.header("📦 Inventory Optimization")

inventory = pd.DataFrame({
    "Product":["A","B","C","D"],
    "Stock":[500,350,200,100],
    "EOQ":[450,300,180,90]
})

st.dataframe(inventory)

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.success("✅ NeuralRetail Dashboard Running Successfully")