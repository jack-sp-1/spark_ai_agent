
from llm_client import ask_llm
from skill_loader import discover_skills


def select_skill(user_question):

    # Step 1: Discover available skills
    skills = discover_skills()

    # Step 2: Prepare skill descriptions
    skill_information = ""

    for skill in skills:
        skill_information += (
            f"Name: {skill['name']}\n"
            f"Description: {skill['description']}\n\n"
        )

    # Step 3: Create routing prompt
    routing_prompt = f"""
You are a skill routing assistant.

Your task is to select the most relevant skill
for the user's question.

Available skills:

{skill_information}

User question:
{user_question}

Rules:
1. Select only from the available skill names.
2. Return only the skill name.
3. If no skill is relevant, return NONE.
"""

    # Step 4: Ask Gemini to select a skill
    selected_skill = ask_llm(routing_prompt)

    selected_skill = selected_skill.strip()

    # Step 5: Validate Gemini's selection
    available_names = [
        skill["name"] for skill in skills
    ]

    if selected_skill not in available_names:
        return None

    return selected_skill
