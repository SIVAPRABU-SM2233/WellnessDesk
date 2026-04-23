import mysql.connector
from dbConnection.db_connection import load_db_config
from logService.logger import logger

db_config = load_db_config()


def book_appointment(slot_id, patient_id):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)

    try:
        logger.info(f"[BOOK_APPOINTMENT] slot_id={slot_id}, patient_id={patient_id}")
        # Mark slot as booked
        cursor.execute("""
                    UPDATE time_slots
                    SET status = 'BOOKED'
                    WHERE slot_id = %s
                """, (slot_id,))

        logger.info(f"[SLOT UPDATED] slot_id={slot_id}")

        # Insert appointment
        cursor.execute("""
                    INSERT INTO appointments (doctor_id, patient_id, slot_id, appointment_date, appointment_time)
                    SELECT doctor_id, %s, slot_id, slot_date, start_time
                    FROM time_slots
                    WHERE slot_id = %s
                    """, (patient_id, slot_id))

        conn.commit()

        if cursor.rowcount == 0:
            raise Exception("Insert failed: No rows inserted")

        logger.info(f"[APPOINTMENT INSERT SUCCESS] slot_id={slot_id} patient_id={patient_id}")

        return {"status": "confirmed"}

    except Exception as e:
        conn.rollback()
        logger.error(f"[BOOKING FAILED] {str(e)}")
        return {"status": "failed", "error": str(e)}
    finally:
        cursor.close()
        conn.close()
