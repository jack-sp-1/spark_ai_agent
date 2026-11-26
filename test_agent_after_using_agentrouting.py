from agent import run_agent

question = "My Spark job has excessive shuffle and spill to disk."

response = run_agent(question)

print(response)