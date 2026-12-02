
from pathlib import Path

from google.genai import types

from llm_client import generate_response
from skill_router import select_skill
from skill_loader import load_skill
from gemini_tools import spark_tools
from tool_executor import execute_tool


MAX_TOOL_ROUNDS = 5


def run_agent(user_question):

    # --------------------------------
    # STEP 1: Load AGENTS.md
    # --------------------------------

    agents_file = Path(__file__).parent / "AGENTS.md"

    agents_instructions = agents_file.read_text(
        encoding="utf-8"
    )

    # --------------------------------
    # STEP 2: Select relevant skill
    # --------------------------------

    selected_skill = select_skill(user_question)

    if selected_skill is None:
        return "No relevant skill found."

    print("Selected skill:", selected_skill)

    # --------------------------------
    # STEP 3: Load SKILL.md
    # --------------------------------

    skill_content = load_skill(selected_skill)

    # --------------------------------
    # STEP 4: Combine instructions
    # --------------------------------

    system_instruction = f"""
GENERAL INSTRUCTIONS:

{agents_instructions}

SPECIALIZED SKILL:

{skill_content}

Follow the general instructions and the
specialized skill while solving the user's problem.

Use available tools when actual metrics or
additional evidence are needed.

Do not invent metrics or claim that a tool
was executed unless its result was provided.
"""

    # --------------------------------
    # STEP 5: Initialize conversation
    # --------------------------------

    history = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(
                    text=user_question
                )
            ]
        )
    ]

    # --------------------------------
    # STEP 6: Start agent loop
    # --------------------------------

    for round_number in range(MAX_TOOL_ROUNDS):

        print(f"\nAgent round: {round_number + 1}")

        response = generate_response(
            contents=history,
            tools=[spark_tools],
            system_instruction=system_instruction
        )

        # --------------------------------
        # STEP 7: Validate Gemini response
        # --------------------------------

        if not response.candidates:
            return "Gemini returned no response."

        model_content = response.candidates[0].content

        if model_content is None:
            return "Gemini returned empty content."

        # Preserve model response in history
        history.append(model_content)

        function_calls = response.function_calls or []

        # --------------------------------
        # STEP 8: Check for final answer
        # --------------------------------

        if not function_calls:
            return response.text or "No text response generated."

        # --------------------------------
        # STEP 9: Execute requested tools
        # --------------------------------

        tool_response_parts = []

        for function_call in function_calls:

            tool_name = function_call.name
            arguments = dict(function_call.args or {})

            print("Requested tool:", tool_name)

            result = execute_tool(
                tool_name,
                arguments
            )

            tool_response_parts.append(
                types.Part.from_function_response(
                    name=tool_name,
                    response=result
                )
            )

        # --------------------------------
        # STEP 10: Add tool results
        # --------------------------------

        history.append(
            types.Content(
                role="user",
                parts=tool_response_parts
            )
        )

        # The loop now calls Gemini again.

    return (
        "Maximum tool rounds reached. "
        "The agent could not complete the investigation."
    )
