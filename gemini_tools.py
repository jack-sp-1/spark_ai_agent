
from google.genai import types

spark_metrics_function = types.FunctionDeclaration(
    name="get_spark_metrics",
    description="Retrieve Spark job-level performance metrics.",
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

task_metrics_function = types.FunctionDeclaration(
    name="get_task_metrics",
    description=(
        "Retrieve Spark task-level metrics to investigate "
        "slow tasks, stragglers and possible data skew."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

# NEW: Kafka consumer lag tool
kafka_consumer_lag_function = types.FunctionDeclaration(
    name="get_kafka_consumer_lag",
    description=(
        "Retrieve Kafka consumer lag for each partition, "
        "including log end offsets, committed offsets "
        "and total consumer lag."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

kafka_partition_metrics_function = types.FunctionDeclaration(
    name="get_kafka_partition_metrics",
    description=(
        "Retrieve Kafka partition-level metrics including "
        "incoming messages per second, outgoing messages per second, "
        "leader broker and assigned consumer. Use this to investigate "
        "partition traffic imbalance and possible hot partitions."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

kafka_cluster_metrics_function = types.FunctionDeclaration(
    name="get_kafka_cluster_metrics",
    description=(
        "Retrieve Kafka broker-level health metrics including "
        "CPU utilization, memory utilization, disk utilization, "
        "network input and network output. Use this to investigate "
        "broker resource pressure and cluster performance."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)


# Kafka replication metrics
kafka_replication_metrics_function = types.FunctionDeclaration(
    name="get_kafka_replication_metrics",
    description=(
        "Retrieve Kafka replication health including replication factor, "
        "replica assignments, ISR, under-replicated and offline partitions. "
        "Use to investigate replication and durability problems."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

# Kafka producer metrics
kafka_producer_metrics_function = types.FunctionDeclaration(
    name="get_kafka_producer_metrics",
    description=(
        "Retrieve Kafka producer throughput, request latency, p99 latency, "
        "errors, retries, batch size, compression, acknowledgements "
        "and idempotence configuration."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

# Kafka consumer metrics
kafka_consumer_metrics_function = types.FunctionDeclaration(
    name="get_kafka_consumer_metrics",
    description=(
        "Retrieve Kafka consumer processing metrics including assigned "
        "partitions, records consumed per second, processing time, CPU "
        "utilization, rebalances and consumer configuration."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)

# Kafka topic metrics
kafka_topic_metrics_function = types.FunctionDeclaration(
    name="get_kafka_topic_metrics",
    description=(
        "Retrieve Kafka topic configuration and metrics including "
        "partition count, replication factor, retention, cleanup policy, "
        "message sizes and topic throughput."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {}
    }
)


kafka_validator_function = types.FunctionDeclaration(
    name="validate_kafka_metrics",
    description=(
        "Validate Kafka investigation results. Check total consumer lag, "
        "partition incoming versus outgoing throughput, replication "
        "factor against ISR count, and topic partition count. "
        "Call this after collecting the required Kafka metrics. "
        "Provide lag_data, partition_data, replication_data and topic_data."
    ),
    parameters_json_schema={
        "type": "object",
        "properties": {
            "lag_data": {
                "type": "object",
                "description": "Output data from get_kafka_consumer_lag"
            },
            "partition_data": {
                "type": "object",
                "description": "Output data from get_kafka_partition_metrics"
            },
            "replication_data": {
                "type": "object",
                "description": "Output data from get_kafka_replication_metrics"
            },
            "topic_data": {
                "type": "object",
                "description": "Output data from get_kafka_topic_metrics"
            }
        },
        "required": [
            "lag_data",
            "partition_data",
            "replication_data",
            "topic_data"
        ]
    }
)




spark_tools = types.Tool(
    function_declarations=[
        # Spark
        spark_metrics_function,
        task_metrics_function,

        # Kafka
        kafka_consumer_lag_function,
        kafka_partition_metrics_function,
        kafka_cluster_metrics_function,
        kafka_replication_metrics_function,
        kafka_producer_metrics_function,
        kafka_consumer_metrics_function,
        kafka_topic_metrics_function,
        
        kafka_validator_function
    ]
)

