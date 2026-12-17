
from pathlib import Path

from google.genai import types

from llm_client import client
from skill_router import select_skill
from skill_loader import load_skill
from tool_executor import execute_tool
from gemini_tools import spark_tools


MODEL = "gemini-3.5-flash-lite"
MAX_TOOL_ROUNDS = 5


# ---------------------------------
# PHASE 1: PREPARATION
# ---------------------------------

def load_agents_instructions():

    agents_file = Path(__file__).parent / "AGENTS.md"

    if not agents_file.exists():
        raise FileNotFoundError("AGENTS.md not found")

    return agents_file.read_text(encoding="utf-8")


def prepare_agent(user_question):

    # Load general instructions
    agents_instructions = load_agents_instructions()

    # Select appropriate skill
    selected_skill = select_skill(user_question)

    if selected_skill is None:
        raise ValueError("No suitable skill found")

    print("Selected skill:", selected_skill)

    # Load selected skill
    skill_content = load_skill(selected_skill)

    # Combine instructions
    system_instructions = f"""
    GENERAL INSTRUCTIONS:

    {agents_instructions}

    SPECIALIZED SKILL:

    {skill_content}
    """

    return system_instructions


# ---------------------------------
# PHASE 2: AGENT EXECUTION
# ---------------------------------

def run_agent(user_question):

    # Step 1: Prepare instructions
    system_instructions = prepare_agent(user_question)
    
    state = {
    "user_question": user_question,
    "metrics": {},
    "validation": None,
    "completed_tools": [],
    "status": "running"
}

    # Step 2: Initialize conversation history
    history = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_question)
            ]
        )
    ]

    # Step 3: Start agent loop
    for round_number in range(MAX_TOOL_ROUNDS):

        print(f"\nAgent round: {round_number + 1}")

        # Step 4: Send request to Gemini
        response = client.models.generate_content(
            model=MODEL,
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction=system_instructions,
                tools=[spark_tools],
                automatic_function_calling=(
                    types.AutomaticFunctionCallingConfig(
                        disable=True
                    )
                )
            )
        )

        # Step 5: Check response
        if not response.candidates:
            return "Gemini returned no candidates."

        model_content = response.candidates[0].content

        if model_content is None:
            return "Gemini returned no message content."

        # Step 6: Preserve model response
        history.append(model_content)

        function_calls = response.function_calls or []

        # Step 7: No function call means final answer
        if not function_calls:

            print("\nAgent completed.")
            state["status"] = "completed"
            print("\n========== FINAL AGENT STATE ==========")
            print(state)
            print("========================================")

            return response.text or (
                "Gemini returned no text response."
            )

        tool_response_parts = []

        # Step 8: Execute requested tools
        for function_call in function_calls[:1]:

            tool_name = function_call.name
            arguments = dict(function_call.args or {})

            if tool_name in state["completed_tools"]:
                print("Tool already executed. Skipping:", tool_name)

                tool_response_parts.append(
        types.Part.from_function_response(
            name=tool_name,
            response={
                "success": False,
                "message": (
                    "This tool has already been executed. "
                    "Use its existing result from the conversation history."
                )
            }
        )
    )

                continue
            print("Executing tool:", tool_name)
            print("Arguments:", arguments)
            

            result = execute_tool(
                tool_name,
                arguments
            )

            print("Tool result:", result)
            
            if result.get("success"):
                if tool_name == "validate_kafka_metrics":
                    state["validation"] = result["result"]

                elif tool_name.startswith("get_"):
                    state["metrics"][tool_name] = result["result"]

                state["completed_tools"].append(tool_name)

            # Step 9: Package tool response
            tool_response_parts.append(
                types.Part.from_function_response(
                    name=tool_name,
                    response=result,
                    #id=function_call.id
                )
            )

        # Step 10: Append tool results
        # Use role="user" for the API endpoint
        # that rejected role="tool" in our earlier test.
        history.append(
            types.Content(
                role="user",
                parts=tool_response_parts
            )
        )

    return (
        "Agent stopped because maximum tool rounds "
        "were reached."
    )
