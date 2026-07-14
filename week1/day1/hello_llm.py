# basic imports
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
# uv add groq python-dotenv // <-- import

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
# model="Llama-3.3-70B-Versatile"
model="llama-3.3-70b-versatile"
role ="user"
prompt = "DO you know APJ abdul Kalam"

message = {
    "role": role,
    # "prompt": prompt  # the documentations tell that is message needs "content" not "prompt" \
    #  the key name should be content the varible can be anything 
    "content": prompt
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)

print(response) # response don't just have noraml chat response but more info 

# We need choices and usage mostly 
#  answer/answers is in choices 

answer = response.choices[0].message.content 
print(answer)