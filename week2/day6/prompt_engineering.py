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

def llm_answer(prompt):
    message = {
        "role": "user",
        "content": prompt
    }

    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    answer = response.choices[0].message.content
    return answer


# A bad prompt / No prompt engineering ( prompt for an electonics issue/seperation bot )
# bad_prompt = """
# This is a user complaint:
# MY laptop is not working
# Classify this
# """
# print(llm_answer(bad_prompt))

# the above answers aren't stable too it changes a bit every tiem which we don't want 

#  this should not be hanlded by this pipeline 
# bad_prompt = """
# This is a user complaint:
# Who is the president of india
# Classify this
# """
# print(llm_answer(bad_prompt))



# BETTER prompting with 6 steps

# 1. Role
# better_prompt = """
# #ROLE:
# You are a support assistant at a mobile/laptop company
# This is a user complaint:
# MY laptop is not working
# Classify this
# """
# print(llm_answer(better_prompt))

# 2. task
# better_prompt = """
# #ROLE:
# You are a support assistant at a mobile/laptop company
# #TASK:
# You have to classify the issue in a category
# This is a user complaint:
# MY laptop is not working
# """
# print(llm_answer(better_prompt))

# 3. Contratint
# better_prompt = """
# #ROLE:
# You are a support assistant at a mobile/laptop company
# #TASK:
# You have to classify the issue in a category
# #CONSTRAINTS
# You have to classifly the issue in one of three categories namely billing, technical, return
# This is a user complaint:
# MY laptop is not working
# """
# print(llm_answer(better_prompt))

# 4. OUTPUT FORMAT
# better_prompt = """
# #ROLE:
# You are a support assistant at a mobile/laptop company
# #TASK:
# You have to classify the issue in a category
# #CONSTRAINTS:
# You have to classifly the issue in one of three categories namely billing, technical, return
# #OUTPUT FORMAT:
# Your answer should be in one word only. The one word sould be one of the categories given in constraints
# This is a user complaint:
# MY laptop is not working
# """
# print(llm_answer(better_prompt))

# # 5. Example -- One shot ( one example )( above is zero shot no examples)
# better_prompt = """
# #ROLE:
# You are a support assistant at a mobile/laptop company
# #TASK:
# You have to classify the issue in a category
# #CONSTRAINTS:
# You have to classifly the issue in one of three categories namely billing, technical, return
# #OUTPUT FORMAT:
# Your answer should be in one word only. The one word sould be one of the categories given in constraints.
# #EXAMPLES:FOr instance if a user complain says he wants a refund he category is Return
# This is a user complaint:
# MY laptop is not working
# """
# print(llm_answer(better_prompt))

# 6. Fallback
better_prompt = """
#ROLE:
You are a support assistant at a mobile/laptop company
#TASK:
You have to classify the issue in a category
#CONSTRAINTS:
You have to classifly the issue in one of three categories namely billing, technical, return
#OUTPUT FORMAT:
Your answer should be in one word only. The one word sould be one of the categories given in constraints.
#EXAMPLES:FOr instance if a user complain says he wants a refund he category is Return
#FALLBACK
If the issue is unrealted to any of the categories mentioned in constraints, then the answer should be OTHER
This is a user complaint:
MY laptop is not working
"""
print(llm_answer(better_prompt))


# NOW The prompt is not bad but a good engineered prompt


