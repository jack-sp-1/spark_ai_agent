
from agent import run_agent



question = """
Investigate the Kafka payments topic.

Check:
1. Consumer lag.
2. Partition traffic distribution.
3. Broker health.
4. Replication and ISR.
5. Producer performance.
6. Consumer processing performance.
7. Topic configuration.

Correlate the metrics and identify possible bottlenecks.
Distinguish confirmed observations from hypotheses.
Recommend corrective actions and explain their trade-offs.
"""


response = run_agent(question)

print("\nFINAL AGENT RESPONSE")
print("=" * 60)

print(response)
