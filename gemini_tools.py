
from google.genai import types


spark_metrics_function = types.FunctionDeclaration(
    name="get_spark_metrics",
    description=(
        "Retrieve Spark job-level performance metrics "
        "including memory, shuffle, spill and failed tasks."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

task_metrics_function = types.FunctionDeclaration(
    name="get_task_metrics",
    description=(
        "Retrieve task-level metrics to investigate "
        "slow tasks, stragglers and data skew."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

spark_tools = types.Tool(
    function_declarations=[
        spark_metrics_function,
        task_metrics_function
    ]
)
