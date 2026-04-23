from services.appointment_service import book_appointment
from services.doctor_service import search_doctor_by_name, get_doctors_by_department
from services.patient_service import search_patient_by_phone, create_new_patient, update_patient_details
from services.slot_service import check_availability
from logService.logger import logger


def route_tool(tool_name, args, state):
    logger.info(f"[ROUTER] Tool: {tool_name} | Args: {args}")
    if tool_name == "search_doctor_by_name":
        return search_doctor_by_name(args["name"])
    elif tool_name == "get_doctors_by_department":
        return get_doctors_by_department(args["department"])
    elif tool_name == "search_patient_by_phone":
        return search_patient_by_phone(args["phone"])
    elif tool_name == "create_new_patient":
        return create_new_patient(args["name"], args["phone"], args["dob"], args["gender"])
    elif tool_name == "update_patient_details":
        # ✅ enforce required field
        patient_id = args.get("patient_id")
        if not patient_id:
            return {"error": "patient_id is required for update_patient_details"}

        # ✅ pass only what exists (dynamic unpacking)
        return update_patient_details(
            patient_id=patient_id,
            name=args.get("name"),
            phone=args.get("phone"),
            dob=args.get("dob"),
            gender=args.get("gender")
        )
    elif tool_name == "check_availability":
        return check_availability(args["doctor_id"], args["slot_date"])
    elif tool_name == "update_state":
        return state.update_state(args["key"], args["value"])
    elif tool_name == "book_appointment":
        return book_appointment(args["slot_id"], args["patient_id"])
    else:
        return {"error": "Unknown tool"}
