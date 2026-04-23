from datetime import datetime
from conversation_manager import process_user_input
from logService.logger import logger
from state.conversation_state import ConversationState

logger.info("\n" + "=" * 60)
logger.info(f"NEW SESSION STARTED at {datetime.now()}")
logger.info("=" * 60 + "\n")

# Instantiating state
state = ConversationState()

print("Welcome to Wellness Desk!")
logger.info(f"[SYSTEM] Welcome to Wellness Desk!")
print("Assistant: How may I help you?")
logger.info(f"[ASSISTANT] How may I help you?")

try:
    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Assistant: Thank you! Ending session.")
            break

        # Send the user input to LLM
        response, tool_result = process_user_input(user_input, state)

        if "END_CONVERSATION" in response:
            clean_response = response.replace("END_CONVERSATION", "").strip()
            print("Assistant:", clean_response)
            break

        print("Assistant:", response)
except Exception as e:
    print(f"error: {str(e)}")
