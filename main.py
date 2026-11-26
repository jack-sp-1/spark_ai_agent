
from tool_agent import run_agent


question = """
My Spark job processes 500 GB of data
and takes 90 minutes.

Please investigate the performance issue.

Check job-level metrics first.
If necessary, inspect task-level metrics.

Identify possible root causes and
recommend optimizations.
"""

answer = run_agent(question)

print("\nFINAL AGENT RESPONSE")
print("=" * 60)
print(answer)
