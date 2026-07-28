import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)
model="llama-3.3-70b-versatile"

prompt = "Explain what is streaming in llm's with 5 different examples."
message={
    "role" : "user",
    "content" : prompt
}
messages=[message]

# streaming for end human user for better human expierence

response1=client.chat.completions.create(model=model, messages=messages)
# print(response1)
answer=response1.choices[0].message.content
print(answer)


stream=client.chat.completions.create(model=model, messages=messages,stream=True) # with stream=True the reposne comes in chunks and stream get updated each time

for chunk in stream:
    # sleep(0.05)
    content = chunk.choices[0].delta.content
    if content:
       print(content, end="", flush=True) 

# The flush=True parameter in print() ensures that each text chunk is immediately written to the terminal buffer rather than waiting for the buffer to fill or the program to exit.
# this loops runs for all chunks coming in the stream