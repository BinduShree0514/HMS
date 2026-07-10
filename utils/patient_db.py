import sqlite3


def get_connection():
    return sqlite3.connect("database/hospital.db")


def add_patient(name, age, gender, phone, address):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO patients(name, age, gender, phone, address)
        VALUES (?, ?, ?, ?, ?)
    """, (name, age, gender, phone, address))

    conn.commit()
    conn.close()


def get_all_patients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    conn.close()

    return patients


def delete_patient(patient_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE patient_id=?",
        (patient_id,)
    )

    conn.commit()

    deleted = cursor.rowcount

    conn.close()

    return deleted