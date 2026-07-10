import sqlite3


def get_connection():
    return sqlite3.connect("database/hospital.db")


def add_doctor(name, specialization, phone, experience):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO doctors(name, specialization, phone, experience)
        VALUES (?, ?, ?, ?)
    """, (name, specialization, phone, experience))

    conn.commit()
    conn.close()


def get_all_doctors():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM doctors")

    doctors = cursor.fetchall()

    conn.close()

    return doctors


def delete_doctor(doctor_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM doctors WHERE doctor_id=?",
        (doctor_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    return deleted