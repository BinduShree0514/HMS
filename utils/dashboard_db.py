import sqlite3


def get_connection():
    return sqlite3.connect("database/hospital.db")


def get_dashboard_data():

    conn = get_connection()
    cursor = conn.cursor()

    # Total Patients
    cursor.execute("SELECT COUNT(*) FROM patients")
    total_patients = cursor.fetchone()[0]

    # Total Doctors
    cursor.execute("SELECT COUNT(*) FROM doctors")
    total_doctors = cursor.fetchone()[0]

    # Total Appointments
    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_appointments = cursor.fetchone()[0]

    # Total Revenue
    cursor.execute("SELECT IFNULL(SUM(amount),0) FROM billing")
    total_revenue = cursor.fetchone()[0]

    conn.close()

    return (
        total_patients,
        total_doctors,
        total_appointments,
        total_revenue
    )