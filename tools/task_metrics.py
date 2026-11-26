
def get_task_metrics():
    """
    Simulated Spark task-level metrics.
    """

    return {
        "total_tasks": 1000,
        "median_task_duration_seconds": 30,
        "max_task_duration_seconds": 600,
        "max_shuffle_read_gb_per_task": 15,
        "median_shuffle_read_gb_per_task": 0.1,
        "failed_tasks": 25
    }
