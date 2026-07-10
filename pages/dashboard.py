import streamlit as st
import plotly.express as px
import pandas as pd
from utils.dashboard_db import get_dashboard_data

st.title("🏥 Hospital Management Dashboard")

patients, doctors, appointments, revenue = get_dashboard_data()

col1, col2 = st.columns(2)

with col1:
    st.metric("👨‍⚕️ Total Patients", patients)

with col2:
    st.metric("🩺 Total Doctors", doctors)

col3, col4 = st.columns(2)

with col3:
    st.metric("📅 Appointments", appointments)

with col4:
    st.metric("💰 Revenue", f"₹{revenue}")
st.subheader("Hospital Statistics")

df = pd.DataFrame({
    "Category": [
        "Patients",
        "Doctors",
        "Appointments"
    ],
    "Count": [
        patients,
        doctors,
        appointments
    ]
})

fig = px.bar(
    df,
    x="Category",
    y="Count",
    text="Count",
    title="Hospital Overview"
)

st.plotly_chart(fig, use_container_width=True)
st.subheader("Revenue Overview")

revenue_df = pd.DataFrame({
    "Category": ["Revenue"],
    "Amount": [revenue]
})

fig2 = px.bar(
    revenue_df,
    x="Category",
    y="Amount",
    text="Amount",
    title="Total Revenue"
)

st.plotly_chart(fig2, use_container_width=True)