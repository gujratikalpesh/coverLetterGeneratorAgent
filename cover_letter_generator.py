"""
**Use Case:** A user pastes a job posting and a short summary of their background. The agent extracts what the employer is really looking for and then writes a tailored cover letter.

**Tool 1 — `extract_job_priorities`**
- Input: job posting text + a short candidate background summary
- Task: Identify the top skills, values, and keywords the employer is prioritising, and match them against the candidate's background
- Output: A prioritised list of selling points the cover letter should emphasise

**Tool 2 — `write_cover_letter`**
- Input: the prioritised selling points from Tool 1 + candidate background
- Task: Write a concise, personalised cover letter (3–4 paragraphs) that connects the candidate's experience to the employer's needs
- Output: A ready-to-send cover letter with a strong opening and clear call-to-action

"""

import logging
import os
import sys

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

logger = logging.getLogger("CoverLetterGenerator")

logger.info("Starting Cover Letter Generator Agent...")

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key or api_key.startswith("sk-your"):
    logger.error("OPENAI_API_KEY not set! Copy .env.example to .env and add your key.")
    sys.exit(1)

logger.info("API key loaded successfully")
logger.info("All LangChain components imported")
logger.info("Initializing the LLM...")

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
    verbose=True,
)

logger.info("LLM initialized: model=gpt-4.1-mini, temperature=0.7")
logger.info("Defining agent tools...")

@tool
def extract_job_priorities(job_posting: str, candidate_background: str) -> str:
    """Identify the employer's top priorities and match them to the candidate's background."""
    logger.info("[Tool] extract_job_priorities called")

    prompt = PromptTemplate(
        input_variables=["job_posting", "candidate_background"],
        template="""You are a professional career writer who crafts cover letters tailored to each specific job posting. 
Given the following job posting and candidate background, identify the employer's top priorities 
and match them to the candidate's experience. 
Use the candidate's background and the employer's needs to generate concise, persuasive output.

Job Posting:
{job_posting}

Candidate Background:
{candidate_background}

Task:
- Identify the top skills, values, and keywords the employer is prioritising.
- Match those priorities to the candidate's experience.
- Produce a prioritised list of selling points the cover letter should emphasise.

Output:
- Return a short numbered or bullet list.
- Keep it concise and focused on the employer's needs.
""",
    )

    formatted_prompt = prompt.format(
        job_posting=job_posting,
        candidate_background=candidate_background,
    )

    logger.info("[Tool: extract_job_priorities] Sending prompt to LLM...")

    response = llm.invoke(formatted_prompt)
    priorities = response.content.strip()

    logger.info("[Tool: extract_job_priorities] output:\n%s", priorities)
    print("\n=== extract_job_priorities output ===")
    print(priorities)
    print("=== end extract_job_priorities output ===\n")

    return priorities


@tool
def write_cover_letter(priorities: str, candidate_background: str) -> str:
    """Write a concise, personalised cover letter using the priorities and candidate background."""
    logger.info("[Tool: write_cover_letter] called")

    prompt = PromptTemplate(
        input_variables=["priorities", "candidate_background"],
        template="""You are a professional career writer who crafts cover letters tailored to 
        each specific job posting. 

Key Selling Points:
{priorities}

Candidate Background:
{candidate_background}

Task:
- Write a concise cover letter in 3-4 paragraphs.
- Open with a strong sentence that references the employer's needs.
- Connect the candidate's experience to the priorities.
- End with a clear call-to-action.

Output:
- Return only the finished cover letter, ready to send.
""",
    )

    formatted_prompt = prompt.format(
        priorities=priorities,
        candidate_background=candidate_background,
    )

    logger.info("[Tool: write_cover_letter] Sending prompt to LLM...")

    response = llm.invoke(formatted_prompt)
    cover_letter = response.content.strip()

    print("\n=== Here is the generated cover letter ===")
    print(cover_letter)
    print("=" * 50 + "\n")

    return cover_letter

tools = [extract_job_priorities, write_cover_letter]
logger.info("Tools defined: %s", [t.name for t in tools])
logger.info("Creating the agent with the defined tools...")

SYSTEM_PROMPT = """You are a professional career writer who crafts cover letters tailored to each 
specific job posting. Your job is to help user write a cover letter that highlights their experience 
and matches the employer's needs.

When the user provides a job posting and a summary of their background, follow these steps:
1. Use the extract_job_priorities tool to identify the employer's top priorities and match them to the candidate's background.
2. Use the write_cover_letter tool to craft a concise, persuasive cover letter that emphasises the identified priorities.
3. Return the final cover letter to the user.
Always use both tools in order: extract first, then write."""

agent_graph = create_agent(
    model=llm,
    tools=tools,
    system_prompt=SYSTEM_PROMPT,
    debug=True,
)

logger.info("Agent created and ready to run!")


def generate_cover_letter(job_posting: str, candidate_background: str) -> str:
    """Extract priorities and write the final cover letter.
    
    args:
        job_posting: The text of the job posting.
        candidate_background: A short summary of the candidate's background.

    returns:
        A concise, persuasive cover letter tailored to the job posting and candidate background.
    """
    logger.info("=" * 60)
    logger.info("Generating cover letter...")
    logger.info("=" * 60)

    result = agent_graph.invoke(
        {"messages": [HumanMessage(content=f"Job Posting:\n{job_posting}\n\nCandidate Background:\n{candidate_background}")]}
    )

    
    final_cover_letter = result["messages"][-1].content.strip()

    logger.info("=" * 60)
    logger.info("Cover letter generated successfully!")
    logger.info("=" * 60)

    return final_cover_letter


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("Welcome to the Cover Letter Generator!")
    print("This tool extracts the employer's priorities and writes a tailored cover letter.")
    print("=" * 50 + "\n")
    print("Paste the job posting and a short summary of your background.")
    print("Type 'quit' or 'q' or 'exit' at any prompt to stop.\n")

    while True:
        job_posting = input("Paste the job posting: ").strip()
        if job_posting.lower() in ["quit", "q", "exit"]:
            print("Goodbye!")
            break

        candidate_background = input("Paste a short summary of your background: ").strip()
        if candidate_background.lower() in ["quit", "q", "exit"]:
            print("Goodbye!")
            break

        try:
            cover_letter = generate_cover_letter(job_posting, candidate_background)

            print("\n" + "=" * 50)
            print("Generated Cover Letter:\n")
            print("=" * 50)
            print(cover_letter)
            print("\n" + "=" * 50 + "\n")

        except Exception as e:
            logger.error("Error generating cover letter: %s", e)
            print(f"An error occurred: {e}")
            print("Please try again or check your input.\n")

        
