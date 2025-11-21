import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
    MODEL = "gpt-3.5-turbo"
    MAX_TOKENS = 1500
    DEFAULT_TEMPERATURE = 0.7
    EXPLANATION_TEMPERATURE = 0.3  # More factual for explanations
    CREATIVE_TEMPERATURE = 0.8     # More creative for examples