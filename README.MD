# 📊 SaaS Funnel Analytics: From Data to Decision

## 📖 Project Overview
This project is a behavioral analytics case study designed to identify where users drop off in a SaaS product journey. I built a custom data engine to simulate 1,200 users and a Streamlit dashboard to visualize key growth metrics.

## 🛠️ The Tech Stack
- **Python**: Data generation and processing.
- **Pandas**: Behavioral event logging and aggregation.
- **Streamlit**: Interactive business intelligence dashboard.

## 🎯 Case Study: Finding the "Leak"
### 1. The Problem
Conversion from Trial to Paid was stagnant. I analyzed user behavior to find the friction points.
### 2. Key Insights
- **Activation Chasm**: The largest drop-off occurs between the "Activation" and "Paid Conversion" stages.
- **Speed to Value**: Users who "Activate" within 3 days are 2x more likely to pay.
- **Retention Risk**: Engagement drops significantly after Day 14.

## 🚀 How to Run Locally
1. Clone this repo: `git clone https://github.com/YOUR_USERNAME/saas-funnel-analytics.git`
2. Install requirements: `pip install -r requirements.txt`
3. Generate data: `python generate_data.py`
4. Launch Dashboard: `streamlit run dashboard.py`