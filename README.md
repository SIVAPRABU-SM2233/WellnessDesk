# WellnessDesk Chatbot

WellnessDesk is a command-line chatbot prototype for clinic appointment workflows. It uses OpenAI for conversation handling and tool calling, with MySQL-backed services for doctors, patients, appointment slots, and bookings.

## Features

- Searches doctors by name or department.
- Looks up patients by phone number.
- Creates and updates patient records.
- Checks appointment slot availability.
- Books appointments through service-layer functions.
- Maintains conversation state across a CLI session.

## Tech Stack

- Python
- OpenAI API
- MySQL
- `mysql-connector-python`

## Project Structure

```text
.
├── app.py
├── conversation_manager.py
├── dbConfig/
│   └── db_config.example.ini
├── dbConnection/
├── helpers/
├── logService/
├── openaiConfig/
├── services/
├── state/
└── tools/
```

## Setup

1. Create and activate a virtual environment.

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies.

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a local database config.

   ```powershell
   Copy-Item dbConfig\db_config.example.ini dbConfig\db_config.ini
   ```

4. Edit `dbConfig\db_config.ini` with your local MySQL credentials.

5. Set your OpenAI API key in the environment.

   ```powershell
   $env:OPENAI_API_KEY = "your_api_key"
   ```

6. Run the chatbot.

   ```powershell
   python app.py
   ```

## Security Notes

- The real database config file, `.env` files, logs, virtual environments, IDE files, and Python cache files are intentionally ignored by git.
- `dbConfig/db_config.example.ini` is a safe template. Do not commit real database passwords or API keys.
- The OpenAI client reads the API key from the environment rather than from source code.

## Portfolio Notes

This project demonstrates a service-oriented Python structure around an LLM-powered workflow: conversation orchestration, tool routing, database integration, and local configuration hygiene.
