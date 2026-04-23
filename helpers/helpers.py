def get_stage(state):
    if state.get_state("appointment_confirmed"):
        return "completed"

    if state.get_state("patient_id"):
        return "patient_ready"

    if state.get_state("slot_id"):
        return "slot_selected"

    if state.get_state("date"):
        return "date_selected"

    if state.get_state("doctor_id"):
        return "doctor_selected"

    return "initial"


def should_compact(state):
    current_stage = get_stage(state)

    if current_stage != state.last_compacted_stage:
        state.last_compacted_stage = current_stage
        return True

    return False


def compact_messages(state):
    state.update_summary()
    state.messages = []



