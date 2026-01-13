import pandas as pd
import random
import os
from datetime import datetime, timedelta

print("1. Script started...")

# Set seed for reproducibility
random.seed(42)

# 1. SETUP FOLDERS
for folder in ["data", "outputs"]:
    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f"Created folder: {folder}")

# 2. CONFIGURATION
NUM_USERS = 1200
funnel_steps = ["Visit", "Signup", "Activation", "Engagement", "Paid Conversion", "Retention"]
conversion_rates = {"Visit": 1.0, "Signup": 0.65, "Activation": 0.55, "Engagement": 0.45, "Paid Conversion": 0.25, "Retention": 0.60}

print("2. Configuration loaded. Starting data generation loop...")

events = []
start_date = datetime.today() - timedelta(days=90)

# 3. GENERATE RAW DATA
for user_id in range(1, NUM_USERS + 1):
    channel = random.choice(["Organic", "Paid", "Referral"])
    company = random.choice(["SMB", "Mid-Market", "Enterprise"])
    current_date = start_date + timedelta(days=random.randint(0, 30))
    reached = True

    for step in funnel_steps:
        if not reached: break
        if random.random() <= conversion_rates[step]:
            events.append({
                "user_id": user_id, "acquisition_channel": channel,
                "company_size": company, "event": step,
                "event_date": current_date, "revenue": random.choice([29, 49, 99]) if step == "Paid Conversion" else 0
            })
            current_date += timedelta(days=random.randint(1, 7))
        else:
            reached = False

print(f"3. Loop finished. Generated {len(events)} event rows.")

# Create the main DataFrame
df = pd.DataFrame(events)

# 4. EXPORT DATA
print("4. Writing files to disk...")

df.to_csv("data/events.csv", index=False)
print(" - Saved data/events.csv")

users_df = df.drop_duplicates(subset="user_id").copy()
users_df["activated"] = users_df["user_id"].isin(df[df["event"] == "Activation"]["user_id"]).astype(int)
users_df["paid"] = users_df["user_id"].isin(df[df["event"] == "Paid Conversion"]["user_id"]).astype(int)
users_df.to_csv("data/users.csv", index=False)
print(" - Saved data/users.csv")

funnel_summary = df["event"].value_counts().reindex(funnel_steps).reset_index()
funnel_summary.columns = ["stage", "users"]
funnel_summary.to_csv("data/funnel.csv", index=False)
print(" - Saved data/funnel.csv")

# Save outputs
overall_funnel = df.groupby("event")["user_id"].nunique().reindex(funnel_steps).reset_index()
overall_funnel.columns = ["event", "user_id"]
overall_funnel.to_csv("outputs/overall_funnel.csv", index=False)
print(" - Saved outputs/overall_funnel.csv")

print("✅ ALL DONE! Refresh your sidebar and check the files now.")