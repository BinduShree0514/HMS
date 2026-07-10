import streamlit as st

st.set_page_config(
    page_title="Hospital Management System",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Hospital Management System")

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Patients",
        "Doctors",
        "Appointments",
        "Billing",
        "Reports"
    ]
)

if page == "Dashboard":
    import pages.dashboard

elif page == "Patients":
    import pages.patients
elif page == "Doctors":
    import pages.doctors
elif page == "Appointments":
    import pages.appointments
elif page == "Billing":
    import pages.billing
