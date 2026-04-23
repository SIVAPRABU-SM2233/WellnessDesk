TOOLS = [{
    "type": "function",
    "function": {
        "name": "search_doctor_by_name",
        "description": "Search doctor by name. 'dr', '.', leading and trailing whitespaces to be removed",
        "parameters": {
            "type": "object",
            "properties": {
                "name": {"type": "string"}
            },
            "required": ["name"]
        }
    }
},
    {
        "type": "function",
        "function": {
            "name": "get_doctors_by_department",
            "description": "Get doctors by department. Proper speciality name should be used",
            "parameters": {
                "type": "object",
                "properties": {
                    "department": {"type": "string"}
                },
                "required": ["department"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_patient_by_phone",
            "description": "Fetch patient details by phone number. Phone number must be a 10 digit number",
            "parameters": {
                "type": "object",
                "properties": {
                    "phone": {"type": "string"}
                },
                "required": ["phone"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_new_patient",
            "description": "Create new patient record using name, dob(YYYY-MM-DD format), gender(F/M), phone(10 digits)",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "dob": {"type": "string"},
                    "gender": {"type": "string"},
                    "phone": {"type": "string"}
                },
                "required": ["name", "dob", "gender", "phone"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_availability",
            "description": "Check available slots for a doctor for the given date. Date format is YYYY-MM-DD",
            "parameters": {
                "type": "object",
                "properties": {
                    "doctor_id": {"type": "integer"},
                    "slot_date": {"type": "string"}

                },
                "required": ["doctor_id", "slot_date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "book_appointment",
            "description": "To book the doctor appointment using slot_id and patient_id.Both slot_id and patient_id must be present",
            "parameters": {
                "type": "object",
                "properties": {
                    "slot_id": {"type": "integer"},
                    "patient_id": {"type": "integer"}

                },
                "required": ["slot_id", "patient_id"]
            }
        }
    },
{
        "type": "function",
        "function": {
            "name": "update_state",
            "description": """To update the conversation_state. Allowed keys: doctor_id, doctor_name, department,
                              date, slot_id, patient_id, phone
                            """,
            "parameters": {
                "type": "object",
                "properties": {
                    "key": {"type": "string"},
                    "value": {"type": "string"}

                },
                "required": ["key", "value"]
            }
        }
    },
{
    "type": "function",
    "function": {
        "name": "update_patient_details",
        "description": """Update patient details in the system. 
        You must provide patient_id. 
        Only include fields that need to be updated (name, phone, dob, gender).""",
        "parameters": {
            "type": "object",
            "properties": {
                "patient_id": {
                    "type": "integer",
                    "description": "Unique ID of the patient"
                },
                "name": {
                    "type": "string",
                    "description": "Patient name"
                },
                "phone": {
                    "type": "string",
                    "description": "10 digit phone number"
                },
                "dob": {
                    "type": "string",
                    "description": "Date of birth in YYYY-MM-DD format"
                },
                "gender": {
                    "type": "string",
                    "description": "Gender (Male/Female/Other)"
                }
            },
            "required": ["patient_id"]
        }
    }
}

]
