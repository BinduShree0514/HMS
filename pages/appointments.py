import streamlit as st
import pandas as pd

from utils.appointment_db import (
    get_patients,
    get_doctors,
    add_appointment,
    get_all_appointments
)

st.title("📅 Appointment Management")

patients = get_patients()
doctors = get_doctors()

patient = st.selectbox(
    "Select Patient",
    patients,
    format_func=lambda x: x[1]
)

doctor = st.selectbox(
    "Select Doctor",
    doctors,
    format_func=lambda x: x[1]
)

date = st.date_input("Appointment Date")
time = st.time_input("Appointment Time")

status = st.selectbox(
    "Status",
    [
        "Scheduled",
        "Completed",
        "Cancelled"
    ]
)

if st.button("Book Appointment"):

    add_appointment(
        patient[0],
        doctor[0],
        str(date),
        str(time),
        status
    )

    st.success("Appointment booked successfully!")
    st.rerun()

st.subheader("Appointments")

appointments = get_all_appointments()

columns = [
    "Appointment ID",
    "Patient ID",
    "Doctor ID",
    "Date",
    "Time",
    "Status"
]

df = pd.DataFrame(appointments, columns=columns)

st.dataframe(df, use_container_width=True)