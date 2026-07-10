import streamlit as st
import pandas as pd

from utils.billing_db import (
    get_appointments,
    add_bill,
    get_all_bills
)

st.title("💰 Billing Management")

appointments = get_appointments()

appointment = st.selectbox(
    "Select Appointment",
    appointments,
    format_func=lambda x: x[1]
)

amount = st.number_input(
    "Amount",
    min_value=0.0,
    step=100.0
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "Cash",
        "UPI",
        "Card"
    ]
)

payment_status = st.selectbox(
    "Payment Status",
    [
        "Paid",
        "Pending"
    ]
)

if st.button("Generate Bill"):

    add_bill(
        appointment[0],
        amount,
        payment_method,
        payment_status
    )

    st.success("Bill generated successfully!")
    st.rerun()

st.subheader("Billing Records")

bills = get_all_bills()

columns = [
    "Bill ID",
    "Patient",
    "Doctor",
    "Amount",
    "Payment Method",
    "Status"
]

df = pd.DataFrame(
    bills,
    columns=columns
)

st.dataframe(df, use_container_width=True)