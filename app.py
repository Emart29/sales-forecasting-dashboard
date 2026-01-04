import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

# Page config
st.set_page_config(
    page_title="Sales Forecasting Dashboard",
    page_icon="📈",
    layout="wide"
)

# Load data and model
@st.cache_data
def load_data():
    df = pd.read_csv('data/SuperstoreSalesDataset.csv')
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')
    df = df.sort_values('Order Date').reset_index(drop=True)
    
    # Create monthly aggregation
    df['Year-Month'] = df['Order Date'].dt.to_period('M')
    monthly_sales = df.groupby('Year-Month')['Sales'].sum().reset_index()
    monthly_sales['Date'] = monthly_sales['Year-Month'].dt.to_timestamp()
    monthly_sales = monthly_sales[['Date', 'Sales']]
    
    return df, monthly_sales

@st.cache_resource
def load_model():
    with open('models/sales_forecast_model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

df, monthly_sales = load_data()
hw_model = load_model()

# Title and intro
st.title("📈 Sales Forecasting Dashboard")
st.markdown("""
Analyze historical sales data and forecast future trends using advanced time series analysis.
Built with **Holt-Winters Exponential Smoothing** for accurate predictions.
""")

# Sidebar
st.sidebar.header("⚙️ Dashboard Controls")

# Date range selector
min_date = df['Order Date'].min().date()
max_date = df['Order Date'].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Forecast period
forecast_months = st.sidebar.slider(
    "Forecast Period (Months)",
    min_value=1,
    max_value=24,
    value=12
)

# Category filter
categories = ['All'] + sorted(df['Category'].unique().tolist())
selected_category = st.sidebar.selectbox("Filter by Category", categories)

# Region filter
regions = ['All'] + sorted(df['Region'].unique().tolist())
selected_region = st.sidebar.selectbox("Filter by Region", regions)

# Filter data
if len(date_range) == 2:
    mask = (df['Order Date'].dt.date >= date_range[0]) & (df['Order Date'].dt.date <= date_range[1])
    filtered_df = df[mask].copy()
else:
    filtered_df = df.copy()

if selected_category != 'All':
    filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    
if selected_region != 'All':
    filtered_df = filtered_df[filtered_df['Region'] == selected_region]

# KPIs
st.header("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    total_sales = filtered_df['Sales'].sum()
    st.metric("Total Sales", f"${total_sales:,.0f}")

with col2:
    avg_order = filtered_df['Sales'].mean()
    st.metric("Average Order Value", f"${avg_order:.2f}")

with col3:
    total_orders = len(filtered_df)
    st.metric("Total Orders", f"{total_orders:,}")

with col4:
    # Calculate growth from previous period
    if len(date_range) == 2:
        days_diff = (date_range[1] - date_range[0]).days
        prev_start = date_range[0] - timedelta(days=days_diff)
        prev_mask = (df['Order Date'].dt.date >= prev_start) & (df['Order Date'].dt.date < date_range[0])
        prev_sales = df[prev_mask]['Sales'].sum()
        if prev_sales > 0:
            growth = ((total_sales - prev_sales) / prev_sales) * 100
            st.metric("Growth vs Previous Period", f"{growth:.1f}%", delta=f"{growth:.1f}%")
        else:
            st.metric("Growth vs Previous Period", "N/A")

# Main visualization
st.header("📉 Sales Trends & Forecast")

# Generate forecast
last_date = monthly_sales['Date'].iloc[-1]
future_dates = pd.date_range(start=last_date + pd.DateOffset(months=1), 
                              periods=forecast_months, freq='MS')
forecast_values = hw_model.forecast(steps=forecast_months)

# Create interactive plot
fig = go.Figure()

# Historical data
fig.add_trace(go.Scatter(
    x=monthly_sales['Date'],
    y=monthly_sales['Sales'],
    mode='lines+markers',
    name='Historical Sales',
    line=dict(color='#1f77b4', width=2),
    marker=dict(size=6)
))

# Forecast
fig.add_trace(go.Scatter(
    x=future_dates,
    y=forecast_values,
    mode='lines+markers',
    name='Forecast',
    line=dict(color='#ff7f0e', width=2, dash='dash'),
    marker=dict(size=8, symbol='diamond')
))

# Confidence interval
lower_bound = forecast_values * 0.8
upper_bound = forecast_values * 1.2

fig.add_trace(go.Scatter(
    x=future_dates.tolist() + future_dates.tolist()[::-1],
    y=upper_bound.tolist() + lower_bound.tolist()[::-1],
    fill='toself',
    fillcolor='rgba(255,127,14,0.2)',
    line=dict(color='rgba(255,255,255,0)'),
    name='Confidence Range (±20%)',
    showlegend=True
))

fig.update_layout(
    title='Monthly Sales: Historical Data & Forecast',
    xaxis_title='Date',
    yaxis_title='Sales ($)',
    hovermode='x unified',
    height=500,
    template='plotly_white'
)

st.plotly_chart(fig, use_container_width=True)

# Forecast table
st.subheader("📅 Detailed Forecast")

forecast_df = pd.DataFrame({
    'Month': future_dates.strftime('%B %Y'),
    'Forecasted Sales': [f"${x:,.2f}" for x in forecast_values],
    'Lower Bound': [f"${x:,.2f}" for x in lower_bound],
    'Upper Bound': [f"${x:,.2f}" for x in upper_bound]
})

st.dataframe(forecast_df, use_container_width=True)

# Download forecast
csv = forecast_df.to_csv(index=False)
st.download_button(
    label="📥 Download Forecast CSV",
    data=csv,
    file_name=f'sales_forecast_{forecast_months}months.csv',
    mime='text/csv'
)

# Additional insights
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Sales by Category")
    category_sales = filtered_df.groupby('Category')['Sales'].sum().sort_values(ascending=False)
    
    fig_cat = px.pie(
        values=category_sales.values,
        names=category_sales.index,
        title='Sales Distribution by Category'
    )
    st.plotly_chart(fig_cat, use_container_width=True)

with col2:
    st.subheader("🗺️ Sales by Region")
    region_sales = filtered_df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
    
    fig_region = px.bar(
        x=region_sales.index,
        y=region_sales.values,
        title='Sales Distribution by Region',
        labels={'x': 'Region', 'y': 'Sales ($)'}
    )
    st.plotly_chart(fig_region, use_container_width=True)

# Model info sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("📈 Model Information")
st.sidebar.info("""
**Forecasting Model:**
- Algorithm: Holt-Winters Exponential Smoothing
- Captures: Trend + Seasonality
- Training Period: 2015-2018
- MAE: $13,133
- RMSE: $18,419

**Key Insights:**
- Strong seasonal pattern (Nov/Dec peaks)
- Consistent upward trend
- 24% YoY growth prediction
""")

st.sidebar.markdown("---")
st.sidebar.markdown("Built by Emmanuel Nwanguma")