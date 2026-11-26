
from tool_executor import execute_tool


# Test 1: Valid tool
result = execute_tool("get_spark_metrics")

print("VALID TOOL RESULT")
print("=" * 50)
print(result)


# Test 2: Invalid tool
result = execute_tool("unknown_tool")

print("\nINVALID TOOL RESULT")
print("=" * 50)
print(result)
