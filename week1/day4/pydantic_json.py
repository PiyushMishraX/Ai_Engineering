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


text = "Hello my name is Suraj, I have a bike which has stopped working . My email is abc@cda.com . My contact no is  1020 "
prompt = f""" 
This is a custome rticket . Please extract the personal information from this.
{text}
"""

message = {
    "role": role,
    "content": prompt
}

messages = [message]
response = client.chat.completions.create(model=model, messages=messages) 
answer = response.choices[0].message.content 
print(f"{answer}\n\n\n") 



# structuring the output
from pydantic import BaseModel
class Ticket(BaseModel):
    name: str 
    email:str
    issue: str # int for storing a number instead of str

schema = Ticket.model_json_schema()
# print(schema)

response_format = {
    "type": "json_object"
}

system_prompt = f"""
Extract the personal information from the ticket strictly based on this schema and give a json output.
{schema}
"""
message_system = {
    "role": "system",
    "content": system_prompt
}

messages = [message_system , message]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format) 
# response format sent with the client chat completions , also word ( json ) should be in prompt in some form ( for groq )

answer = response.choices[0].message.content 
print(f"{answer}\n\n\n") 

# reading the json 
import json
raw_json = answer
data_file=json.loads(raw_json) # covert to data file(json) using json library
# print(data_file)
ticket=Ticket(**data_file)
# print(ticket)

# we can give the json to next layer or pass these directly to make things even easier
print(ticket.name)
print(ticket.email)
print(ticket.issue)