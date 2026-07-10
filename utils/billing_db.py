import sqlite3


def get_connection():
    return sqlite3.connect("database/hospital.db")


def get_appointments():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            a.appointment_id,
            p.name || ' - ' || d.name
        FROM appointments a
        JOIN patients p
            ON a.patient_id = p.patient_id
        JOIN doctors d
            ON a.doctor_id = d.doctor_id
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def add_bill(appointment_id, amount, payment_method, payment_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO billing
        (appointment_id, amount, payment_method, payment_status)
        VALUES (?, ?, ?, ?)
    """, (
        appointment_id,
        amount,
        payment_method,
        payment_status
    ))

    conn.commit()
    conn.close()


def get_all_bills():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            b.bill_id,
            p.name,
            d.name,
            b.amount,
            b.payment_method,
            b.payment_status

        FROM billing b

        JOIN appointments a
            ON b.appointment_id = a.appointment_id

        JOIN patients p
            ON a.patient_id = p.patient_id

        JOIN doctors d
            ON a.doctor_id = d.doctor_id
    """)

    data = cursor.fetchall()

    conn.close()

    return data