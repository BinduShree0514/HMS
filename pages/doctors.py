import streamlit as st
import pandas as pd

from utils.doctor_db import (
    add_doctor,
    get_all_doctors,
    delete_doctor
)

st.title("👨‍⚕️ Doctor Management")

# ---------------- Add Doctor ----------------

st.subheader("Add New Doctor")

name = st.text_input("Doctor Name")
specialization = st.text_input("Specialization")
phone = st.text_input("Phone Number")
experience = st.number_input(
    "Experience (Years)",
    min_value=0,
    max_value=50
)

if st.button("Save Doctor"):

    if name.strip() == "":
        st.error("Doctor name is required!")

    else:
        add_doctor(
            name,
            specialization,
            phone,
            experience
        )

        st.success("Doctor added successfully!")
        st.rerun()

# ---------------- View Doctors ----------------

st.subheader("Doctor Records")

doctors = get_all_doctors()

columns = [
    "Doctor ID",
    "Name",
    "Specialization",
    "Phone",
    "Experience"
]

df = pd.DataFrame(doctors, columns=columns)

st.dataframe(df, use_container_width=True)

# ---------------- Delete Doctor ----------------

st.subheader("Delete Doctor")

doctor_id = st.number_input(
    "Enter Doctor ID",
    min_value=1,
    step=1
)

if st.button("Delete Doctor"):

    deleted = delete_doctor(doctor_id)

    if deleted:
        st.success("Doctor deleted successfully!")
        st.rerun()
    else:
        st.error("Doctor ID not found!")