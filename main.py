from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Read keys (may be empty if you didn’t add them yet)
weather_key = os.getenv("API_KEY_WEATHER")
traffic_key = os.getenv("API_KEY_TRAFFIC")
openai_key = os.getenv("OPENAI_API_KEY")

print("Weather API Key:", weather_key)
print("Traffic API Key:", traffic_key)
print("OpenAI API Key:", openai_key)
