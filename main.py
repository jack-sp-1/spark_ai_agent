
from agent import run_agent



question = """
Investigate the Kafka payments topic.

Retrieve:
1. Consumer lag metrics.
2. Partition metrics.
3. Replication metrics.
4. Topic metrics.

After retrieving these metrics, call validate_kafka_metrics
and pass all four metric datasets to it.

Use the validation results in your final diagnosis.

Clearly distinguish confirmed findings from hypotheses.
"""


response = run_agent(question)

print("\nFINAL AGENT RESPONSE")
print("=" * 60)

print(response)
