
from pathlib import Path

from llm_client import ask_llm
from skill_loader import load_skill
from skill_router import select_skill


def run_agent(user_question):

    # Step 1: Load general instructions
    agents_file = Path(__file__).parent / "AGENTS.md"

    agents_instructions = agents_file.read_text(
        encoding="utf-8"
    )

    # Step 2: Dynamically select skill
    selected_skill = select_skill(user_question)

    if selected_skill is None:
        return "I could not identify a suitable skill."

    print("Selected skill:", selected_skill)

    # Step 3: Load selected skill
    skill_content = load_skill(selected_skill)

    # Step 4: Combine context
    full_prompt = f"""
GENERAL INSTRUCTIONS:
{agents_instructions}

SPECIALIZED SKILL:
{skill_content}

USER QUESTION:
{user_question}
"""

    # Step 5: Generate response
    response = ask_llm(full_prompt)

    return response

