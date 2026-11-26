
from agent import run_agent

question = """
My Spark job processes 500 GB of data.
It takes 90 minutes to complete.
How can I investigate the performance issue?
"""

response = run_agent(question)

print("\nAGENT RESPONSE")
print("=" * 60)
print(response)
