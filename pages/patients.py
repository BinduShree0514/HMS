import streamlit as st
import pandas as pd

from utils.patient_db import (
    add_patient,
    get_all_patients,
    delete_patient
)

st.title("👨‍⚕️ Patient Management")

# ---------------- Add Patient ----------------

st.subheader("Add New Patient")

name = st.text_input("Patient Name")
age = st.number_input("Age", min_value=0, max_value=120)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
phone = st.text_input("Phone Number")
address = st.text_area("Address")

if st.button("Save Patient"):

    if name.strip() == "":
        st.error("Patient name is required!")

    else:
        add_patient(name, age, gender, phone, address)
        st.success("Patient added successfully!")
        st.rerun()

# ---------------- View Patients ----------------

st.subheader("Patient Records")

patients = get_all_patients()

columns = [
    "Patient ID",
    "Name",
    "Age",
    "Gender",
    "Phone",
    "Address"
]

df = pd.DataFrame(patients, columns=columns)

st.dataframe(df, use_container_width=True)

# ---------------- Delete Patient ----------------

st.subheader("Delete Patient")

patient_id = st.number_input(
    "Enter Patient ID",
    min_value=1,
    step=1
)

if st.button("Delete Patient"):

    deleted = delete_patient(patient_id)

    if deleted:
        st.success("Patient deleted successfully!")
        st.rerun()
    else:
        st.error("Patient ID not found!")