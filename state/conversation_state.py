from logService.logger import logger

class ConversationState:

    def __init__(self):
        self.state = {
            "doctor_options": None,
            "doctor_id": None,
            "doctor_name": None,
            "department": None,
            "symptoms": None,
            "date": None,
            "slot_options": None,
            "slot_id": None,
            "patient_id": None,
            "patient_name": None,
            "phone": None,
            "appointment_confirmed": False
        }

        self.messages = []
        self.summary = ""
        self.last_compacted_stage = None

    def update_state(self, key, value):
        logger.info(f"[STATE UPDATE] {key} → {value}")
        self.state[key] = value
        self.update_summary()
        return self.get_all_state()

    def get_state(self, key):
        return self.state[key]

    def get_all_state(self):
        return self.state

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})

    def get_messages(self):
        return self.messages

    def update_summary(self):
        s = self.state

        parts = []

        if s["doctor_name"]:
            parts.append(f"Doctor: {s['doctor_name']}")

        if s["department"]:
            parts.append(f"Department: {s['department']}")

        if s["date"]:
            parts.append(f"Date: {s['date']}")

        if s["slot_id"]:
            parts.append(f"Slot selected")

        if s["patient_id"]:
            parts.append(f"Patient identified")

        self.summary = " | ".join(parts)

    def get_summary(self):
        return self.summary




