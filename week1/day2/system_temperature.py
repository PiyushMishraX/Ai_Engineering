import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model="llama-3.3-70b-versatile"
role ="user"
prompt = "How are you? "

#System
message_system = {
    "role": "system",
    "content": "You are a professinal Trader"
}

message = {
    "role": role,
    "content": prompt
}

# Without sytem role
messages = [message]

response = client.chat.completions.create(model=model, messages=messages)

answer = response.choices[0].message.content 
print(answer)


# With system role
messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages)


answer = response.choices[0].message.content 
print(answer)