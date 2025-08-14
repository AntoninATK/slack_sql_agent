import os
from dotenv import load_dotenv

print("Script is running...")

load_dotenv()  # Loads variables from .env

api_key = os.getenv("API_KEY")
env = os.getenv("ENVIRONMENT")

print("API_KEY:", api_key)
print("ENVIRONMENT:", env)
