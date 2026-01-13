import streamlit as st
import pandas as pd

# 1. SET PAGE CONFIG
st.set_page_config(page_title="SaaS Funnel Analytics", layout="wide")

# 2. HEADER SECTION
st.title("📊 SaaS Funnel Analytics Dashboard")

st.markdown("""
### Executive Summary
Conversion drops sharply from **Trial → Paid**, indicating activation and pricing friction.
Users who complete key actions within the first **3 days** convert at a significantly
higher rate. Retention decays after **Day 14**, suggesting weak habit formation beyond onboarding.
""")

# 3. LOAD DATA
try:
    users = pd.read_csv("data/users.csv")
    events = pd.read_csv("data/events.csv")
    funnel = pd.read_csv("data/funnel.csv")
    overall_funnel = pd.read_csv("outputs/overall_funnel.csv")
    channel_funnel = pd.read_csv("outputs/channel_funnel.csv")
except FileNotFoundError as e:
    st.error(f"❌ Data file not found: {e}")
    st.stop()

# 4. KEY METRICS CALCULATION
st.divider()
st.subheader("Business Performance Metrics")
col1, col2, col3, col4, col5 = st.columns(5)

total_users = len(users)
activated_users = users["activated"].sum()
paid_users = users["paid"].sum()
total_revenue = events["revenue"].sum()
arpu = total_revenue / total_users if total_users > 0 else 0

activation_rate = (activated_users / total_users * 100) if total_users > 0 else 0
trial_to_paid = (paid_users / activated_users * 100) if activated_users > 0 else 0

col1.metric("Total Users", f"{total_users:,}")
col2.metric("Activation Rate", f"{activation_rate:.1f}%")
col3.metric("Trial → Paid", f"{trial_to_paid:.1f}%")
col4.metric("Total Revenue", f"${total_revenue:,.0f}")
col5.metric("ARPU", f"${arpu:.2f}")

# 5. SIDEBAR FILTERS
st.sidebar.header("Dashboard Filters")
available_channels = channel_funnel["acquisition_channel"].unique()
selected_channel = st.sidebar.selectbox("Select Acquisition Channel", available_channels)

# 6. MAIN VISUALS
st.divider()
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("Overall Funnel Performance")
    st.bar_chart(overall_funnel.set_index("event")["user_id"])
    st.caption("User drop-off at each stage of the funnel.")

with right_col:
    st.subheader("User Segmentation (by Activity)")
    user_activity = events.groupby("user_id").size().reset_index(name="actions")
    user_activity["segment"] = pd.qcut(
        user_activity["actions"],
        q=[0, 0.5, 0.8, 1.0],
        labels=["Low Engagement", "Casual Users", "Power Users"],
        duplicates='drop'
    )
    st.bar_chart(user_activity["segment"].value_counts())

# 7. CHANNEL DRILLDOWN
st.divider()
st.subheader(f"Deep Dive: {selected_channel} Channel Funnel")
channel_data = channel_funnel[channel_funnel["acquisition_channel"] == selected_channel]
st.bar_chart(channel_data.set_index("event")["user_id"])