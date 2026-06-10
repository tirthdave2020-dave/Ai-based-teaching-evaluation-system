from groq import Groq
import os

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def setup_client():
    return Groq(api_key=GROQ_API_KEY)

