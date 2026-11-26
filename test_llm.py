
from llm_client import ask_llm

prompt = "Explain Spark shuffle in simple terms."

answer = ask_llm(prompt)

print("GEMINI RESPONSE:")
print(answer)
