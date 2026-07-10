import sqlite3

# Connect to database
conn = sqlite3.connect("database/hospital.db")

# Create cursor
cursor = conn.cursor()
#--------------PATIENT TABLE
# Create Patients table
cursor.execute("""
CREATE TABLE IF NOT EXISTS patients (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    gender TEXT,
    phone TEXT,
    address TEXT
)
""")
#----------DOCTOR TABLE -----------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT,
    phone TEXT,
    experience INTEGER
)
""")
# -------------------- Appointments Table --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    appointment_time TEXT,
    status TEXT,

    FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
)
""")
# -------------------- Billing Table --------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS billing (
    bill_id INTEGER PRIMARY KEY AUTOINCREMENT,
    appointment_id INTEGER,
    amount REAL,
    payment_method TEXT,
    payment_status TEXT,

    FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id)
)
""")

# Save changes
conn.commit()

print("Tables created successfully!")

# Close connection
conn.close()