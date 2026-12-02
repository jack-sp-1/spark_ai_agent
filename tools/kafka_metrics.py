
def get_kafka_consumer_lag():

    return {
        "cluster_name": "production-kafka",
        "consumer_group": "payment-processing-group",
        "topic": "payments",

        "partitions": [
            {
                "partition": 0,
                "log_end_offset": 10000,
                "committed_offset": 9000,
                "consumer_lag": 1000
            },
            {
                "partition": 1,
                "log_end_offset": 15000,
                "committed_offset": 12000,
                "consumer_lag": 3000
            },
            {
                "partition": 2,
                "log_end_offset": 20000,
                "committed_offset": 18000,
                "consumer_lag": 2000
            }
        ],

        "total_consumer_lag": 6000
    }



def get_kafka_partition_metrics():

    return {
        "topic": "payments",

        "partitions": [
            {
                "partition": 0,
                "leader_broker": 1,
                "incoming_messages_per_sec": 1000,
                "outgoing_messages_per_sec": 950,
                "assigned_consumer": "consumer-1"
            },
            {
                "partition": 1,
                "leader_broker": 2,
                "incoming_messages_per_sec": 5000,
                "outgoing_messages_per_sec": 2000,
                "assigned_consumer": "consumer-2"
            },
            {
                "partition": 2,
                "leader_broker": 3,
                "incoming_messages_per_sec": 1200,
                "outgoing_messages_per_sec": 1150,
                "assigned_consumer": "consumer-3"
            }
        ]
    }



def get_kafka_cluster_metrics():

    return {
        "cluster_name": "production-kafka",

        "brokers": [
            {
                "broker_id": 1,
                "cpu_utilization_percent": 45,
                "memory_utilization_percent": 65,
                "disk_utilization_percent": 70,
                "network_in_mbps": 120,
                "network_out_mbps": 110
            },
            {
                "broker_id": 2,
                "cpu_utilization_percent": 88,
                "memory_utilization_percent": 82,
                "disk_utilization_percent": 75,
                "network_in_mbps": 450,
                "network_out_mbps": 300
            },
            {
                "broker_id": 3,
                "cpu_utilization_percent": 40,
                "memory_utilization_percent": 60,
                "disk_utilization_percent": 68,
                "network_in_mbps": 100,
                "network_out_mbps": 95
            }
        ]
    }



def get_kafka_replication_metrics():

    return {
        "cluster_name": "production-kafka",
        "topics": [
            {
                "topic": "payments",
                "partition": 0,
                "leader_broker": 1,
                "replication_factor": 3,
                "replicas": [1, 2, 3],
                "isr": [1, 2, 3],
                "under_replicated": False,
                "offline": False
            },
            {
                "topic": "payments",
                "partition": 1,
                "leader_broker": 2,
                "replication_factor": 3,
                "replicas": [2, 1, 3],
                "isr": [2, 1],
                "under_replicated": True,
                "offline": False
            },
            {
                "topic": "payments",
                "partition": 2,
                "leader_broker": 3,
                "replication_factor": 3,
                "replicas": [3, 1, 2],
                "isr": [3, 1, 2],
                "under_replicated": False,
                "offline": False
            }
        ]
    }



def get_kafka_producer_metrics():

    return {
        "producer_application": "payment-producer",
        "topic": "payments",
        "records_sent_per_sec": 7200,
        "record_error_rate_percent": 0.5,
        "retry_rate_per_sec": 150,
        "average_request_latency_ms": 85,
        "p99_request_latency_ms": 250,
        "batch_size_bytes": 32768,
        "compression_type": "lz4",
        "acks": "all",
        "idempotence_enabled": True
    }



def get_kafka_consumer_metrics():

    return {
        "consumer_group": "payment-processing-group",
        "consumers": [
            {
                "consumer_id": "consumer-1",
                "assigned_partitions": [0],
                "records_consumed_per_sec": 950,
                "average_processing_time_ms": 10,
                "cpu_utilization_percent": 45,
                "rebalance_count": 1
            },
            {
                "consumer_id": "consumer-2",
                "assigned_partitions": [1],
                "records_consumed_per_sec": 2000,
                "average_processing_time_ms": 35,
                "cpu_utilization_percent": 92,
                "rebalance_count": 4
            },
            {
                "consumer_id": "consumer-3",
                "assigned_partitions": [2],
                "records_consumed_per_sec": 1150,
                "average_processing_time_ms": 12,
                "cpu_utilization_percent": 50,
                "rebalance_count": 1
            }
        ],
        "consumer_configuration": {
            "max_poll_records": 500,
            "max_poll_interval_ms": 300000,
            "session_timeout_ms": 45000,
            "enable_auto_commit": False
        }
    }



def get_kafka_topic_metrics():

    return {
        "topic": "payments",
        "partitions_count": 3,
        "replication_factor": 3,
        "retention_hours": 168,
        "cleanup_policy": "delete",
        "message_size_avg_bytes": 2048,
        "message_size_max_bytes": 8192,
        "total_messages_in_per_sec": 7200,
        "total_messages_out_per_sec": 4100,
        "partition_count": 3,
        "min_insync_replicas": 2
    }
