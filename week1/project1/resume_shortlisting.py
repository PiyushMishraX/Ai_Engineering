import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key not found")

client = Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"


# JOB DESCRIPTION
class Ticket(BaseModel):
    required_skills: list[str]
    qualifications: list[str]
    expierence: int
    expeirence_required: list[str]
    project_portfolio_desired: list[str]
    misc_requirements: list[str]

schema_job_desc = Ticket.model_json_schema()

response_format = {
    "type": "json_object"
}

system_prompt_job_desc = f"""
Extract the information from job description strictly based on this schema and give a json output.
{schema_job_desc}
"""
message_system_job_desc = {
    "role": "system",
    "content": system_prompt_job_desc
}

role="user"
job_desc = """
Job Description: Full-Stack Software Engineer
About Us
We are a fast-growing technology company dedicated to building scalable, user-centric web applications. We value continuous learning, clean code, and collaborative problem-solving. We are looking for a motivated Full-Stack Developer to join our engineering team and help drive our product forward.

Role Overview
As a Full-Stack Software Engineer, you will be responsible for designing, developing, and maintaining both frontend user interfaces and robust backend services. You will work closely with cross-functional teams to translate product requirements into high-quality, scalable technical solutions.

Key Responsibilities
Develop responsive, high-performance web applications using modern frontend frameworks.

Design, build, and maintain efficient, secure, and reusable backend APIs and services.

Optimize applications for maximum speed, scalability, and seamless user experience.

Collaborate with UI/UX designers and product managers to implement intuitive user interfaces.

Write clean, well-documented, and testable code while participating in peer code reviews.

Troubleshoot, debug, and resolve production issues across the entire stack.

Expanded Breakdown: Requirements & Qualifications
Below is the detailed breakdown of the specific skills, experience levels, and project benchmarks expected for this position.

### Technical Skills
Frontend Development: HTML5, CSS3 (including CSS Grid/Flexbox), JavaScript (ES6+), and modern frontend libraries like React.js.

Backend Development: Node.js, Express.js, and building RESTful APIs.

Database Management: Proficiency with NoSQL databases (e.g., MongoDB/Mongoose) and familiarity with relational databases.

Version Control & Tools: Git, GitHub, and browser developer tools for debugging.

Core Concepts: DOM manipulation, state management, client-server data fetching, and asynchronous JavaScript.

### Experience & Competencies
Professional Background: 0–2 years of hands-on experience in full-stack web development (internships, freelance, or personal engineering initiatives are highly valued).

Problem Solving: Proven ability to analyze complex technical problem statements, optimize logic, and debug lifecycle or state-syncing issues.

Agility & Collaboration: Experience participating in hackathons, competitive programming, or collaborative team environments is a major plus.

Best Practices: Understanding of responsive design, local storage integration for data persistence, and application performance optimization.

### Desired Projects & Practical Portfolio
An ideal candidate's portfolio should demonstrate practical mastery through production-ready applications, such as:

Interactive Web Applications: Applications that leverage complex frontend mechanics (e.g., a real-time, browser-based image editor utilizing the HTML5 Canvas API to manage filters and presets).

State-Driven & Logical Apps: Projects demonstrating strict state management and algorithmic logic (e.g., a responsive classic Snake Game with CSS Grid and persistent high-score tracking via LocalStorage).

Dynamic Data Applications: Applications handling dynamic rendering and user interaction data (e.g., a web-based quiz engine utilizing Vanilla JavaScript DOM manipulation to manage arrays of data and track real-time metrics).
"""

prompt_job_desc = f"""
This is a Job Descirption.
Please extract the information from this.
{job_desc}
"""

message_job_desc = {
    "role": role,
    "content": prompt_job_desc
}

messages_job_desc = [message_system_job_desc, message_job_desc]

response_job_desc = client.chat.completions.create(model=model, messages=messages_job_desc,
response_format=response_format)
answer_job_desc = response_job_desc.choices[0].message.content


# RESUME PARSING

class Ticket(BaseModel):
    skills: list[str]
    qualifications: list[str]
    expierence: int
    expeirences: list[str]
    projects: list[str]
    misc_info_and_skills: list[str]

schema_resume = Ticket.model_json_schema()


system_prompt_resume = f"""
Extract the information from resume strictly based on this schema and give a json output.
{schema_resume}
"""
message_system_resume = {
    "role": "system",
    "content": system_prompt_resume
}

role="user"

resume = """
Alex Mercer
Full-Stack Software Engineer | alex.mercer@email.com | github.com/alexm | linkedin.com/in/alexm

Technical Skills

Languages & Frontend: JavaScript (ES6+), HTML5, CSS3, CSS Grid, Flexbox, React.js, HTML5 Canvas API

Backend & Databases: Node.js, Express.js, MongoDB, Mongoose ODM, RESTful APIs

Tools & Methodologies: Git, GitHub, Agile/Scrum, Chrome DevTools, LocalStorage API

Experience
Full-Stack Developer Intern | TechSolutions Inc. | June 2025 – Present

Developed and maintained responsive web applications utilizing the MERN stack, improving user engagement by 15%.

Designed and integrated secure RESTful APIs with Express and Mongoose, reducing data fetching latency by 20%.

Collaborated in an agile team environment, participating in peer code reviews and debugging complex state-syncing issues.

Projects
Browser-Based Image Editor

Built a responsive, real-time image manipulation tool using Vanilla JavaScript and the HTML5 Canvas API.

Implemented custom image filters and presets, resolving critical canvas lifecycle and state synchronization bugs.
Responsive Logic Game (Snake)

Engineered a classic Snake game using HTML5 and CSS Grid, ensuring seamless cross-device responsiveness.

Integrated LocalStorage API to track and persist user high scores across browser sessions.
"""

prompt_resume = f"""
This is a Job Descirption.
Please extract the information from this.
{resume}
"""

message_resume = {
    "role": role,
    "content": prompt_resume
}

messages_resume = [message_system_resume, message_resume]

response_resume = client.chat.completions.create(model=model, messages=messages_resume,
response_format=response_format)

answer_resume = response_resume.choices[0].message.content

print(f"{answer_job_desc}\n\n\n\n{answer_resume}")



# Resume matchning
from pydantic import Field
class Ticket(BaseModel):
    match_score: int = Field(ge=1, le=100)
    selected: bool
    reasons: list[str]

schema = Ticket.model_json_schema()


system_prompt = f"""
Match the resume and job descriptions properly and genrate a response strictly based on this schema in json output
{schema}
"""
message_system = {
    "role": "system",
    "content": system_prompt
}

role = "user"

# prompt = f"""
# These are the josn object of Job Descirption and resume.
# Match them and genrate match score , should they be selected and reason to select or not select
# {answer_job_desc}
# {answer_resume}
# """

prompt = f"""
These are the  Job Descirption and resume.
Match them and genrate match score , should they be selected and reason to select or not select
{job_desc}
{resume}
"""

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages,
response_format=response_format)

answer = response.choices[0].message.content

print(answer)