import pandas as pd
import os

# Load data
df = pd.read_csv("saas_events.csv")
df["event_date"] = pd.to_datetime(df["event_date"])

# Ensure outputs folder exists
os.makedirs("outputs", exist_ok=True)

funnel_order = [
    "Visit",
    "Signup",
    "Activation",
    "Engagement",
    "Paid Conversion",
    "Retention"
]

# ---------- Overall Funnel ----------
overall_funnel = (
    df.groupby("event")["user_id"]
    .nunique()
    .reindex(funnel_order)
    .reset_index()
)

overall_funnel["conversion_rate"] = (
    overall_funnel["user_id"] / overall_funnel["user_id"].iloc[0]
)

overall_funnel.to_csv("outputs/overall_funnel.csv", index=False)

# ---------- Funnel by Acquisition Channel ----------
channel_funnel = (
    df.groupby(["event", "acquisition_channel"])["user_id"]
    .nunique()
    .reset_index()
)

channel_funnel.to_csv("outputs/channel_funnel.csv", index=False)

# ---------- Paid Conversion by Segment ----------
paid_users = df[df["event"] == "Paid Conversion"]

segment_conversion = (
    paid_users.groupby(["acquisition_channel", "company_size"])["user_id"]
    .nunique()
    .reset_index()
    .rename(columns={"user_id": "paid_users"})
)

segment_conversion.to_csv("outputs/segment_conversion.csv", index=False)

# ---------- Revenue Summary ----------
revenue_summary = (
    df[df["revenue"] > 0]
    .groupby("acquisition_channel")["revenue"]
    .sum()
    .reset_index()
)

revenue_summary.to_csv("outputs/revenue_summary.csv", index=False)

print("✅ Analysis complete. Tables saved in /outputs folder.")
