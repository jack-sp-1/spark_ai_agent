
def validate_kafka_metrics(
    lag_data,
    partition_data,
    replication_data,
    topic_data
):
    findings = []

    # 1. Validate total consumer lag
    partitions = lag_data.get("partitions", [])

    calculated_lag = sum(
        p.get("consumer_lag", 0)
        for p in partitions
    )

    reported_lag = lag_data.get("total_consumer_lag")

    if calculated_lag == reported_lag:
        findings.append({
            "check": "total_consumer_lag",
            "status": "PASS",
            "details": f"Total lag is correctly calculated: {calculated_lag}"
        })
    else:
        findings.append({
            "check": "total_consumer_lag",
            "status": "FAIL",
            "details": (
                f"Calculated lag is {calculated_lag}, "
                f"but reported lag is {reported_lag}"
            )
        })

    # 2. Validate incoming versus outgoing traffic
    for partition in partition_data.get("partitions", []):

        incoming = partition.get("incoming_messages_per_sec", 0)
        outgoing = partition.get("outgoing_messages_per_sec", 0)

        difference = incoming - outgoing

        if difference > 0:
            status = "BACKLOG_GROWING"
        elif difference < 0:
            status = "BACKLOG_REDUCING"
        else:
            status = "BALANCED"

        findings.append({
            "check": f"partition_{partition['partition']}_throughput",
            "status": status,
            "details": (
                f"Incoming: {incoming}/sec, "
                f"Outgoing: {outgoing}/sec, "
                f"Difference: {difference}/sec"
            )
        })

    # 3. Validate replication factor against ISR
    for partition in replication_data.get("topics", []):

        replication_factor = partition.get("replication_factor", 0)
        isr_count = len(partition.get("isr", []))

        if isr_count == replication_factor:
            status = "PASS"
        else:
            status = "UNDER_REPLICATED"

        findings.append({
            "check": f"partition_{partition['partition']}_replication",
            "status": status,
            "details": (
                f"Replication factor: {replication_factor}, "
                f"ISR count: {isr_count}"
            )
        })

    # 4. Validate topic partition count
    actual_partition_count = len(
        partition_data.get("partitions", [])
    )

    reported_partition_count = topic_data.get("partitions_count")

    if actual_partition_count == reported_partition_count:
        status = "PASS"
    else:
        status = "FAIL"

    findings.append({
        "check": "topic_partition_count",
        "status": status,
        "details": (
            f"Actual partition records: {actual_partition_count}, "
            f"Reported topic count: {reported_partition_count}"
        )
    })

    return {
        "validation_success": True,
        "findings": findings
    }
