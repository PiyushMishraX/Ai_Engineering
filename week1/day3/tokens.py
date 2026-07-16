# file name cannot be token.py if using .env file 
#  basic imports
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
prompt1 = "Hi"
prompt2 = "Hi!"
prompt3 = "Explain time travel in Details under 100 words"
prompt4 = "Write a 1000 word essay on Machine Learning"

prompts = [prompt1, prompt2, prompt3, prompt4]

for prompt in prompts:
    message = {
        "role": role,
        "content": prompt
    }
    messages = [message]
    # response = client.chat.completions.create(model=model, messages=messages)

    # limit on tokens using max_tokens = 50 ( it is tokens taken for answer genration ( completion_tokens ))
    response = client.chat.completions.create(model=model, messages=messages, max_tokens=50)
    # response = client.chat.completions.create(model=model, messages=messages, max_tokens=5000)
    # print(response) 

    usage = response.usage # usage stores what how much resouces , tokens, time etc are used in the input and resonse generation 
    # print(usage)
    print(f"Prompt: {prompt} --> Your token: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish reason: {response.choices[0].finish_reason} " ) 

# Finish reason: {response.choices[0].finish_reason}  --> This shows the reason to finish the response generation 
# "stop" means naturally completed
# "length" means token limit exceeded
 



# answer = response.choices[0].message.content 
# print(answer)