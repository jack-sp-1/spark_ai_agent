
def get_spark_metrics():

    """
    Simulates retrieving Spark job metrics.
    Later, we will connect this to actual Spark monitoring data.
    """

    metrics = {
        "job_id": "SPARK_101",
        "job_duration_minutes": 90,
        "input_data_gb": 500,
        "executor_memory_used_percent": 85,
        "shuffle_read_gb": 120,
        "shuffle_write_gb": 95,
        "disk_spill_gb": 40,
        "total_tasks": 1000,
        "failed_tasks": 25
    }

    return metrics
