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

umsg = input("Type Here...: ")

# Send prompt to AI
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=umsg
)

# Print AI response
print("\n\nAI Response:", response.text)

client.close()