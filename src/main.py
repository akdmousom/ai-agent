#This code is working 

import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")

# Check API Key
if not api_key:
    print("API Key not found!")
    exit()

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send prompt to AI
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="You are a Linux Server Monitoring Assistant. Introduce yourself."
)

# Print AI response
print(response.text)

client.close()