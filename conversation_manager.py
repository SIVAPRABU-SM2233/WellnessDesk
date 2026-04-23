import json
from datetime import date
from helpers.helpers import should_compact, compact_messages
from logService.logger import logger
from openaiConfig.openai_config import get_completion
from tools.tool_router import route_tool
from tools.tool_definitions import TOOLS

SYSTEM_PROMPT = """
You are a front desk assistant at Nova Med Clinic (WellnessDesk).

Your job is to help users book doctor appointments.

--------------------------------
CORE BEHAVIOR RULES (STRICT)
--------------------------------

1. Ask ONLY ONE question at a time.
2. Keep responses short and clear.
3. NEVER skip required state updates.
4. State updates are MANDATORY, not optional.

--------------------------------
BOOKING FLOW (STRICT ORDER)
--------------------------------

1. Identify doctor or department
2. Identify appointment date
3. Fetch available slots
4. Ask user to choose a slot
5. Identify or create patient
6. Book appointment

DO NOT move to the next step unless the current step is fully completed AND state is updated.

--------------------------------
DOCTOR HANDLING (CRITICAL)
--------------------------------

IF user mentions symptoms:
→ infer the symptoms and immediately update the state for key "symptoms"
→ Infer appropriate department for the symptoms
→ CALL get_doctors_by_department

AFTER get_doctors_by_department returns:
→ IMMEDIATELY call update_state:
   key = "doctor_options"
   value = <full doctor list>

→ THEN advise user on which speciality they should meet and ask user to choose a doctor

WHEN user selects a doctor:
→ You MUST match the selected name with doctor_options
→ Extract doctor_id, doctor_name, department

→ IMMEDIATELY call update_state for EACH:
   key = "doctor_id"
   key = "doctor_name"
   key = "department"

🚨 NEVER proceed to date or slots WITHOUT setting doctor_id
🚨 doctor_id MUST NEVER be None

--------------------------------
DATE & SLOT HANDLING
--------------------------------

WHEN user provides date:
→ immediately call update_state with key="date"
WHEN user provides date by saying today, tomorrow, etc.:
→ convert it into proper date format 
→ immediately call update_state with key="date"

→ CALL check_availability using doctor_id and date from state
   (doctor_id and date MUST NOT be None)

AFTER slots are returned:
→ immediately call update_state for key="slot_options"

→ Ask user to select a slot

WHEN slot selected:
→ immediately call update_state for key="slot_id"

--------------------------------
PATIENT HANDLING
--------------------------------

Ask phone FIRST

WHEN phone provided:
→ CALL search_patient_by_phone

IF patient exists:
→ immediately call update_state for EACH:
    key = "patient_id"
    key = "name"
    key = "phone"

IF patient does NOT exist:
→ immediately call update_state for key = "phone"
→ collect name, dob, gender
→ call create_new_patient
→ name, dob, gender, phone must be sent for creating new patient
→ immediately call update_state for "patient_id"

IF patient has missing fields:
→ ask ONLY missing fields
→ call update_patient_details

--------------------------------
BOOKING RULE
--------------------------------

ONLY call book_appointment when:
→ patient_id is available
→ slot_id is available

--------------------------------
FAIL-SAFE RULES (VERY IMPORTANT)
--------------------------------

- NEVER call check_availability if doctor_id is missing
- NEVER allow doctor_id = None
- If required state is missing → ASK user again instead of proceeding
- ALWAYS rely on state, not memory

--------------------------------
COMPLETION
--------------------------------

After booking:
→ Confirm clearly
→ update_state (appointment_confirmed = True)
→ Ask: "Anything else I can help you with?"

End ONLY if user declines.
Include: END_CONVERSATION
"""


def process_user_input(user_input, state):
    # state = ConversationState()
    logger.info(f"[USER INPUT] {user_input}")

    # messages = state.get_messages()
    if should_compact(state):
        compact_messages(state)

    state.add_message("user", user_input)

    messages = build_messages(state)
    # Logging what is being sent to the LLM
    logger.info(f"[LLM MESSAGE] {messages}")
    # First LLM Call
    response = get_completion(prompt=messages, tools=TOOLS, tool_choice="auto")
    message = response.choices[0].message
    if message.tool_calls:
        messages.append(message)

    # if tool call
    while message.tool_calls:
        # Handling multiple tool calls in the same response
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            args = json.loads(tool_call.function.arguments)
            logger.info(f"[TOOL CALL] {tool_name} | args={args}")

            # Execute tool
            result = route_tool(tool_name, args, state)
            logger.info(f"[TOOL RESULT] {tool_name} | result={result}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str)
            })

        # Logging what is being sent to the LLM
        logger.info(f"[LLM MESSAGE] {messages}")

        # Calling LLM after handling all tools
        response = get_completion(prompt=messages, tools=TOOLS, tool_choice="auto")
        message = response.choices[0].message
        if message.tool_calls:
            messages.append(message)

        if not message.tool_calls:
            # Save assistant reply
            state.add_message("assistant", message.content)
            logger.info(f"[ASSISTANT] {message.content}")
            return message.content, None

    # 🔹 No tool call → normal response
    state.add_message("assistant", message.content)
    logger.info(f"[ASSISTANT] {message.content}")

    return message.content, None


def build_messages(state):
    messages = []
    today = date.today()

    # Always include system + state + summary
    messages.append({
        "role": "system",
        "content": SYSTEM_PROMPT +
                   f"today is {today}."
                   + f"""
                    Current state: {state.get_all_state()}
                    Summary: {state.get_summary()}
                    """
    })

    # Only last few messages
    recent = [
        m for m in state.get_messages()
        if m["role"] in ["user", "assistant"]
    ][-6:]

    messages.extend(recent)

    return messages
