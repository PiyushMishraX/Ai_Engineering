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
# role ="user"
# prompt = "How are you? "

# #System
# message_system = {
#     "role": "system",
#     "content": "You are a professinal Trader"
# }

# message = {
#     "role": role,
#     "content": prompt
# }

# # Without sytem role
# messages = [message]

# response = client.chat.completions.create(model=model, messages=messages)

# answer = response.choices[0].message.content 
# print(answer)


# # With system role
# messages = [message_system, message]

# response = client.chat.completions.create(model=model, messages=messages)


# answer = response.choices[0].message.content 
# print(answer)


# TEMPERATURE -->
# Temperature by default is 0 meaning safe. range is [0,2]

role ="user"
# prompt = "Give me one movie idea , 2 lines"
prompt = "Give 5 names for a coffee shop, do not explain"

message_system = {
    "role": "system",
    # "content": "you are a movie ideator"
    "content": "you are business generator"
}
message = {
    "role": role,
    "content": prompt
}

# Without sytem role and temperature ( default is 0 too )
messages = [ message]
response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content 
print(answer,"\n\n")

# temperature = 0
messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, temperature=0)
answer = response.choices[0].message.content 
print(answer,"\n\n")

# temperature = 1
messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, temperature=1)
answer = response.choices[0].message.content 
print(answer,"\n\n")

# temperature = 2
messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages, temperature=2)
answer = response.choices[0].message.content 
print(answer,"\n\n")