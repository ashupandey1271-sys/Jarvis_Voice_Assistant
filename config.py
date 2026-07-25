import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"

# Voice settings
VOICE_RATE = 170       # speed of speech
VOICE_VOLUME = 1.0     # 0.0 to 1.0
WAKE_WORD = "jarvis"   # say this before a command (optional use)
