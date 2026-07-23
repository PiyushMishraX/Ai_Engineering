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

JD = """
Job Description
Role Title: Customer Service Representative
Company: Retail Services Inc.
Duties: Answer customer phone calls, reply to support emails, and solve basic order issues.
Requirements: High school diploma, good typing speed, and a friendly attitude.
"""

RESUME = """
Name: Alex Smith
Contact: alex.smith@email.com | 555-0199
Summary: Friendly and organized helper with strong communication skills and basic computer knowledge.
Experience:
Cashier, QuickMart (2024–2025) — Greeted shoppers, handled cash, and resolved customer questions.
Education: High School Diploma, Central High School (2024)
"""

def ask_llm(system_prompt, user_prompt):
    system_message = {
        "role": "system",
        "content": system_prompt
    }
    user_message = {
        "role": "user",
        "content": user_prompt
    }

    messages = [ system_message, user_message]
    response = client.chat.completions.create(model = model, messages = messages )
    answer = response.choices[0].message.content
    return answer

# Step 1 resume extraction ( till now jd and resume are global variable if they aren't then we can add the argument passing too )
def step1_resume_extract():
    system_prompt = """
    You area professional HR asistant. Extract the skills from the candidate resume provided.
    Only return the skills no other information. DO not invent any skill by yourself.
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt = f"""
    Extract the skills from this resume
    {RESUME}
    """
    return ask_llm(system_prompt, user_prompt)


# Step 2 JD extraction 
def step2_JD_extract():
    system_prompt = """
    You area professional HR asistant. Extract the skills from the candidate Job description provided.
    Only return the skills no other information. DO not invent any skill by yourself.
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt = f"""
    Extract the skills from this resume
    {JD}
    """
    return ask_llm(system_prompt, user_prompt)

# step 3
def step3_match(candidate, jd):
    system_prompt = """
    You are a professinjal HR assistant. compare the skills of candidate and the skills required in the JD and produce a final score between 1 and 100, also produce a short verdict whether the candidate is a good fit for the role
    """
    user_prompt = f"""
    Compare and match the skills
    JD: 
    {jd}
    Candidate:
    {candidate}
    """
    return ask_llm(system_prompt, user_prompt)


# Prompt chaining --> Step by step execution of prompt s
candidate = step1_resume_extract()
print(candidate)
sleep(2)

jd = step2_JD_extract()
print(jd)
sleep(2)

score = step3_match(candidate, jd)
print(score)