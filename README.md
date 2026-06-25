# Cover Letter Generator - LangChain Agent Project

A LangChain-based project that creates tailored cover letters by extracting job requirements and matching them to candidate background. The agent uses two specialized tools to analyze the job posting and write a personalized, persuasive cover letter.

## What You'll Learn

- How to build a multi-tool agent using LangChain + OpenAI
- How to create tools using the `@tool` decorator
- How an agent orchestrates multiple tools in sequence
- How `PromptTemplate` shapes LLM output
- How the agent's tool-calling loop works (think -> act -> observe -> repeat)

## How It Works

```
Job Posting + Candidate Background
       |
       v
  [Agent thinks: "I need to extract the employer's priorities"]
       |
       v
  [Tool 1: extract_job_priorities] --> identifies employer needs and matches candidate strengths
       |
       v
  [Agent thinks: "Now I should write a tailored cover letter"]
       |
       v
  [Tool 2: write_cover_letter] --> creates a 3-4 paragraph personalized cover letter
       |
       v
  Final cover letter returned to user
```

## Prerequisites

- Python 3.10 or higher
- An OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows (PowerShell):**
  ```powershell
  venv\Scripts\Activate
  ```
- **macOS / Linux:**
  ```bash
  source venv/bin/activate
  ```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set up your API key

Copy the example env file and add your real key:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder with your actual OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

## Run

```bash
python cover_letter_generator.py
```

You'll see an interactive prompt:

```
==================================================
Welcome to the Cover Letter Generator!
This tool extracts the employer's priorities and 
writes a tailored cover letter.
==================================================

Paste the job posting and a short summary of your background.
Type 'quit' or 'q' or 'exit' at any prompt to stop.

Paste the job posting:
```

Paste the job posting, then your background summary. The agent will extract priorities and generate a personalized cover letter.

## Example

**Input (Job Posting):**
```
Senior Software Engineer - Remote
We're looking for an experienced engineer with 5+ years in Python, 
microservices architecture, and cloud deployment (AWS/GCP). 
You should be a strong communicator and mentor junior team members.
```

**Input (Candidate Background):**
```
I have 6 years of Python development experience building microservices. 
I've worked with AWS and Docker containerization. 
I've also mentored 3 junior developers.
```

**Output:**
```
Dear Hiring Manager,

I am excited to apply for the Senior Software Engineer position at your company. 
With over six years of hands-on experience building scalable microservices in Python 
and deploying applications on AWS, I am confident in my ability to contribute 
significantly to your team from day one.

Throughout my career, I have developed a strong track record of designing and 
implementing robust cloud-based solutions. My expertise in containerization with 
Docker and proficiency in AWS services have allowed me to architect systems that 
are both efficient and maintainable. I take pride in writing clean, production-grade 
code that adheres to best practices in microservices architecture.

Beyond my technical skills, I have actively invested in mentoring junior developers. 
I believe that great engineering is built on strong communication and knowledge-sharing, 
which aligns with your emphasis on team collaboration and mentorship.

I would welcome the opportunity to discuss how my experience and passion for software 
engineering can help your team achieve its goals. Thank you for considering my application.

Best regards,
[Your Name]
```

## Project Structure

```
.
├── cover_letter_generator.py  # Main agent code (fully commented)
├── requirements.txt           # Python dependencies
├── .env.example               # API key template
├── .gitignore                 # Keeps secrets and venv out of git
└── README.md                  # This file
```

## How the Agent Works

### Tool 1: `extract_job_priorities`
- **Input:** Job posting text + candidate background summary
- **Purpose:** Identifies the employer's top skills, values, and keywords; matches them against candidate strengths
- **Output:** A prioritized list of selling points the cover letter should emphasize

### Tool 2: `write_cover_letter`
- **Input:** Prioritized selling points + candidate background
- **Purpose:** Writes a 3-4 paragraph personalized cover letter that connects experience to employer needs
- **Output:** A polished, ready-to-send cover letter with strong opening and call-to-action

## Tech Stack

- [LangChain](https://python.langchain.com/) - Framework for building LLM applications
- [OpenAI GPT-4o-mini](https://platform.openai.com/) - The LLM powering the agent
- [python-dotenv](https://pypi.org/project/python-dotenv/) - Environment variable management

## Tips for Best Results

1. **Detailed Job Posting:** Paste the complete job posting, not just the title. More context helps the agent extract precise priorities.
2. **Relevant Background:** Provide a focused summary of your relevant experience, skills, and achievements. Include specific technologies and accomplishments.
3. **Customize the Output:** The generated cover letter is a starting point. Personalize it further with company name, specific role details, and your voice.
4. **Review Before Sending:** Always proofread the generated letter and ensure it matches your actual experience.

## Troubleshooting

| Issue | Solution |
|---|---|
| `OPENAI_API_KEY not set` | Copy `.env.example` to `.env` and add your actual API key from OpenAI. |
| Agent produces vague output | Provide more detailed job posting and background information. |
| Tool not being called | Check your `.env` file and ensure the API key is valid. |
| Timeout or slow response | The LLM may be slow; wait a moment and try again. Check your internet connection. |

## Key Takeaways

1. **Agent Orchestration:** Agents can chain multiple tools to solve complex tasks step-by-step.
2. **Tool Design:** Well-designed tools with clear inputs and outputs lead to better agent behavior.
3. **Prompting:** Clear, specific system prompts guide agents to produce relevant, targeted results.
4. **Error Handling:** Robust error handling ensures a better user experience when things go wrong.
