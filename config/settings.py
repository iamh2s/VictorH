# config/settings.py

import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Access key from environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY") # Replace with your Groq API key

conversation_history = []
is_speaking = False
stop_speaking = False
