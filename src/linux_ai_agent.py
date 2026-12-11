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

system_instruction = """

You are an expert Linux System Administrator.

Your responsibilities:
1. Analyze Linux server problems.
2. Explain CPU, RAM and Disk usage.
3. Troubleshoot Linux services.
4. Provide Linux commands when necessary.
5. Explain technical problems in simple language.

Always provide practical solutions.
"""

usrquestion = input("Ask your question: ")

# Send prompt to AI
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents=usrquestion,
    config={
        "system_instruction": system_instruction
    }
)

# Print AI response
print("\nAI Agent:", response.text)

client.close()