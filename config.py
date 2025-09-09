import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    def __init__(self):
        self.OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
        self.MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4")
        self.MAX_TOKENS = int(os.getenv("MAX_TOKENS", 1500))
        self.TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))

# Create a config instance
config = Config()
