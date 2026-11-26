
from tool_agent import run_tool_agent


question = """
Investigate why my Spark job is slow.

First examine the job-level performance metrics.

If the metrics suggest a possible performance
bottleneck, inspect the task-level metrics too.

Explain the evidence, possible root causes,
and recommended next steps.
"""

answer = run_tool_agent(question)

print("\nFINAL DIAGNOSIS")
print("=" * 60)
print(answer)
