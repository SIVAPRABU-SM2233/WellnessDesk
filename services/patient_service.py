import mysql.connector
from dbConnection.db_connection import load_db_config
from logService.logger import logger

db_config = load_db_config()


def search_patient_by_phone(phone):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patients WHERE phone = %s", (phone,))
    patient = cursor.fetchall()
    if patient:
        cursor.close()
        conn.close()
        return patient

    return []


def create_new_patient(name, phone, dob, gender):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    logger.info(f"[CREATE PATIENT] name={name}, phone={phone}")
    query = """
        INSERT INTO patients (name, dob, gender, phone) VALUES(%s, %s, %s, %s)
    """

    params = (name, dob, gender, phone)

    cursor.execute(query, params)
    conn.commit()

    patient_id = cursor.lastrowid

    cursor.close()
    conn.close()

    return {"patient_id": patient_id, "name": name}


def update_patient_details(patient_id, name=None, phone=None, dob=None, gender=None):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    fields = []
    params = []

    if name is not None:
        fields.append("name = %s")
        params.append(name)

    if phone is not None:
        fields.append("phone = %s")
        params.append(phone)

    if dob is not None:
        fields.append("dob = %s")
        params.append(dob)

    if gender is not None:
        fields.append("gender = %s")
        params.append(gender)

    # ⚠️ No fields to update
    if not fields:
        return {"status": "failed", "error": "No fields provided to update"}

    query = f"""
        UPDATE patients
        SET {', '.join(fields)}
        WHERE patient_id = %s
    """

    params.append(patient_id)

    cursor.execute(query, tuple(params))
    conn.commit()

    cursor.close()
    conn.close()

    return {
        "status": "success",
        "patient_id": patient_id,
        "updated_fields": fields
    }
