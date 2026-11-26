
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

if not MODEL:
    raise ValueError("GEMINI_MODEL is missing from .env")


client = genai.Client(api_key=api_key)


def generate_response(
    contents,
    tools=None,
    system_instruction=None
):
    config = types.GenerateContentConfig(
        tools=tools,
        system_instruction=system_instruction,
        automatic_function_calling=(
            types.AutomaticFunctionCallingConfig(
                disable=True
            )
        )
    )

    return client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=config
    )


def ask_llm(prompt):

    response = generate_response(
        contents=prompt
    )

    return response.text
