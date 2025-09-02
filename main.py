from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Read values
api_key = os.getenv("OPENAI_API_KEY")
debug_mode = os.getenv("DEBUG")

print(f"API Key: {api_key}")
print(f"Debug Mode: {debug_mode}")
