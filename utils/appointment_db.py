import sqlite3


def get_connection():
    return sqlite3.connect("database/hospital.db")


def get_patients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT patient_id, name FROM patients")
    data = cursor.fetchall()

    conn.close()

    return data


def get_doctors():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT doctor_id, name FROM doctors")
    data = cursor.fetchall()

    conn.close()

    return data


def add_appointment(patient_id, doctor_id, date, time, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO appointments
        (patient_id, doctor_id, appointment_date, appointment_time, status)
        VALUES (?, ?, ?, ?, ?)
    """, (patient_id, doctor_id, date, time, status))

    conn.commit()
    conn.close()


def get_all_appointments():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            a.appointment_id,
            p.name,
            d.name,
            a.appointment_date,
            a.appointment_time,
            a.status

        FROM appointments a

        JOIN patients p
            ON a.patient_id = p.patient_id

        JOIN doctors d
            ON a.doctor_id = d.doctor_id
    """)

    data = cursor.fetchall()

    conn.close()

    return data