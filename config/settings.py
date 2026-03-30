import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL")
OUTPUT_PATH = os.getenv("OUTPUT_PATH")
