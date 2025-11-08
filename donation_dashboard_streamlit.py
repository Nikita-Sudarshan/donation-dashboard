import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv("donations_dummy.csv", parse_dates=["Date"])

st.set_page_config(page_title="Donation Dashboard", layout="wide")
st.title("💙 Donation Tracking Dashboard")
st.caption("A simple dashboard using dummy donation data")


total_donations = df["Amount"].sum()
num_donors = df["Donor"].nunique()
num_donations = len(df)

col1, col2, col3 = st.columns(3)
col1.metric("💰Total Donations", f"₹{total_donations:,}")
col2.metric("🙋‍♀️ Number of Donors", num_donors)
col3.metric("📦 Total DonationS Made", num_donations)


st.subheader("📈 Donation Trends Over Time")

donations_by_date= df.groupby(df["Date"].dt.date)["Amountit is "].sum().reset_index()

fig, ax = plt.subplots()
ax.plot(donations_by_date["Date"], donations_by_date["Amount"], marker="o", color="teal")
ax.set_xlabel("Date")
ax.set_ylabel("Donation Amount (₹)")
ax.set_title("Daily Donation Trend")
ax.tick_params(axis="x", rotation=45)
st.pyplot(fig)

st.subheader("🧾 Recent Donations")
st.dataframe(df.sort_values("Date", ascending=False).head(10))