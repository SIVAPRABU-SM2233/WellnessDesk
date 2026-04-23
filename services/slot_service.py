import mysql.connector
from datetime import date, datetime
from dbConnection.db_connection import load_db_config
from logService.logger import logger

db_config = load_db_config()


# Check doctor availability
def check_availability(doctor_id, slot_date):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    logger.info(f"[CHECK AVAILABILITY] doctor_id={doctor_id}, date={slot_date}")

    today = date.today()
    current_time = datetime.now().time()

    # Convert input string into date object
    if isinstance(slot_date, str):
        slot_date = datetime.strptime(slot_date, "%Y-%m-%d").date()

    # Case 1: Past date
    if slot_date < today:
        cursor.close()
        conn.close()
        return []

    # Base query
    query = """
        SELECT slot_id, start_time, end_time
        FROM time_slots
        WHERE doctor_id = %s
        AND slot_date = %s
        AND status = 'AVAILABLE'
    """

    params = [doctor_id, slot_date]

    # Case 2: Today --> filter past time slots
    if slot_date == today:
        query += " AND start_time > %s"
        params.append(current_time)

    # Execute query
    cursor.execute(query, params)
    result = cursor.fetchall()
    logger.info(f"[AVAILABLE SLOTS COUNT] {len(result)}")

    cursor.close()
    conn.close()

    return result
