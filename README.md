# Sales Forecasting Dashboard 📈

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-red.svg)
![Statsmodels](https://img.shields.io/badge/Statsmodels-0.14+-green.svg)

An interactive time series forecasting dashboard that predicts future sales with 83% accuracy using Holt-Winters Exponential Smoothing.

## 🎯 Project Overview

This project analyzes 4 years of retail sales data (2015-2018) to forecast future sales trends. The system identifies seasonal patterns, growth trends, and provides actionable business insights through an interactive web dashboard.

## 📊 Key Features

- **Advanced Time Series Forecasting**: Holt-Winters Exponential Smoothing with trend and seasonality
- **Interactive Dashboard**: Real-time filtering by date, category, and region
- **Multiple Visualizations**: Historical trends, forecasts with confidence intervals, sales breakdowns
- **Business Metrics**: KPIs including total sales, average order value, growth rates
- **Exportable Forecasts**: Download predictions as CSV for business planning
- **Model Comparison**: Evaluated 3 different forecasting approaches

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas & NumPy**: Data manipulation and numerical operations
- **Statsmodels**: Time series modeling and forecasting
- **Scikit-learn**: Model evaluation metrics
- **Streamlit**: Interactive web application framework
- **Plotly**: Dynamic and interactive visualizations
- **Jupyter Notebook**: Exploratory data analysis

## 📁 Project Structure

```text
sales-forecasting-dashboard/
│
├── data/
│   └── SuperstoreSalesDataset.csv
│
├── notebooks/
│   └── 01_sales_forecasting_analysis.ipynb
│
├── models/
│   └── sales_forecast_model.pkl
│
│── screenshots/
│     └── forecast.png
│     
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository

```bash
git clone https://github.com/Emart29/sales-forecasting-dashboard.git
cd sales-forecasting-dashboard
```

1. Install dependencies

```bash
pip install -r requirements.txt
```

1. Run the application

```bash
streamlit run app.py
```

1. Open your browser and navigate to `http://localhost:8501`

## 📈 Model Performance

### Models Evaluated

| Model | MAE | RMSE | R² Score |
| ------- | ----- | ------ | ---------- |
| **Holt-Winters (Selected)** | **$13,133** | **$18,419** | **0.32** |
| Linear Regression | $34,823 | $38,180 | -1.90 |
| Moving Average | $36,186 | $42,566 | N/A |

### Why Holt-Winters?

- **64% better accuracy** than baseline methods
- Captures both **trend** (20-30% YoY growth) and **seasonality** (Nov/Dec spikes)
- Handles complex patterns in retail sales data
- Provides reliable forecasts with quantified uncertainty

## 🔍 Key Insights

### Business Findings

1. **Strong Seasonality**: November and December consistently show 2-3x higher sales
2. **Growth Trajectory**: 50% total growth from 2015 to 2018
   - 2016: -4.3% (decline)
   - 2017: +30.6% (recovery)
   - 2018: +20.3% (sustained growth)
3. **Category Performance**: Technology drives highest revenue, followed by Furniture
4. **Regional Patterns**: West and East regions contribute 50%+ of total sales

### 2019 Forecast

- **Predicted Total Sales**: $899,039
- **Expected Growth**: +24.5% over 2018
- **Peak Months**: November ($114K) and December ($116K)

## 💡 Business Impact

- **Inventory Planning**: Optimize stock levels based on predicted demand
- **Revenue Forecasting**: Accurate financial planning and budgeting
- **Resource Allocation**: Staff scheduling aligned with expected sales volumes
- **Marketing Strategy**: Time campaigns to maximize ROI during peak periods
- **Risk Management**: Identify potential revenue shortfalls early

## 📊 Dataset

- **Source**: Superstore Sales Dataset (Retail)
- **Size**: 9,800 orders across 4 years
- **Time Period**: January 2015 - December 2018
- **Features**: 18 attributes including customer demographics, products, regions, and sales amounts
- **Aggregation**: Monthly time series (48 data points)

## 🎓 Learning Outcomes

- Time series decomposition (trend, seasonality, residuals)
- Forecasting model selection and evaluation
- Handling seasonal patterns in business data
- Interactive dashboard development
- Statistical model interpretation
- Business insight generation from data

## 🔮 Future Improvements

- [ ] Add Prophet model for comparison
- [ ] Implement ARIMA/SARIMA models
- [ ] Add anomaly detection for unusual sales patterns
- [ ] Create customer segmentation analysis
- [ ] Build automated alert system for forecast deviations
- [ ] Add product-level forecasting
- [ ] Integrate external factors (holidays, economic indicators)

## 📸 Screenshots

### Forecast Visualization

![Forecast](screenshots/forecast.png)

## 👤 Author

**[Emmanuel Nwanguma]**

- LinkedIn: [Nwanguma Emmanuel](https://www.linkedin.com/in/nwangumaemmanuel)
- GitHub: [Emart29](https://github.com/Emart29)
- Email: <nwangumaemmanuel29@gmail.com>

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Dataset from Kaggle Superstore Sales
- Inspired by real-world retail forecasting challenges

---

⭐ **Star this repo if you find it helpful!**

📧 **Open to feedback and collaboration**
