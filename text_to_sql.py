import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key not found. Check your .env file.")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

print("OpenAI client initialized successfully!")

# Test API connection
response = client.responses.create(
    model="gpt-6.2-sol",
    input="Explain what Text-to-SQL means in one sentence."
)

print("\nOpenAI Response:")
print(response.output_text)