
from tools.spark_metrics import get_spark_metrics
from tools.task_metrics import get_task_metrics


tool_registry = {
    "get_spark_metrics": get_spark_metrics,
    "get_task_metrics": get_task_metrics
}


def execute_tool(tool_name, arguments=None):

    if arguments is None:
        arguments = {}

    if tool_name not in tool_registry:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}"
        }

    if not isinstance(arguments, dict):
        return {
            "success": False,
            "error": "Tool arguments must be a dictionary"
        }

    tool_function = tool_registry[tool_name]

    try:
        result = tool_function(**arguments)

        return {
            "success": True,
            "result": result
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
