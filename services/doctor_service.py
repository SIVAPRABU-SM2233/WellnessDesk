import mysql.connector
import re
from datetime import date, datetime
from dbConnection.db_connection import load_db_config

db_config = load_db_config()


# search doctor by name
def search_doctor_by_name(name: str):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    # Normalize input
    name = name.lower()

    # Remove "dr", dots, extra spaces
    name = re.sub(r'\bdr\b', '', name)
    name = name.replace('.', ' ')
    name = name.strip()

    query = """
        SELECT d.doctor_id, d.name, dep.name AS department
        FROM doctors d
        JOIN departments dep ON d.department_id = dep.department_id
        WHERE LOWER(d.name) LIKE %s"""

    params = name.lower()

    cursor.execute(query, (f"%{params}%",))
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result


# Find doctors by department
def get_doctors_by_department(department: str):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT d.doctor_id, d.name
        FROM doctors d
        JOIN departments dep ON d.department_id = dep.department_id
        WHERE LOWER(dep.name) = %s"""

    params = (department.lower(),)

    cursor.execute(query, params)
    result = cursor.fetchall()

    cursor.close()
    conn.close()

    return result
