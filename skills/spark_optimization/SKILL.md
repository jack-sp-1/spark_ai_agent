
---
name: spark_optimization
description: Investigate and optimize Apache Spark and PySpark job performance.
---

# Spark Optimization Skill

## When to use this skill

Use this skill when the user asks about:

- Slow Spark jobs
- Spark performance optimization
- Excessive shuffling
- Data skew
- Join performance
- Memory issues
- Executor performance
- Partition optimization

## Investigation Procedure

### Step 1: Understand the problem
Identify:
- Job duration
- Input data size
- Number of partitions
- Spark cluster configuration
- Whether the job is batch or streaming

### Step 2: Analyze the execution plan
Look for:
- Exchange operators
- Sort operations
- Broadcast joins
- Sort-merge joins
- Wide transformations
- Repeated scans

### Step 3: Analyze data skew
Check:
- Uneven partition sizes
- Skewed keys
- Long-running tasks
- Large differences between task execution times

### Step 4: Analyze shuffle
Investigate:
- Shuffle read
- Shuffle write
- Number of shuffle partitions
- Spill to disk
- Unnecessary repartition operations

### Step 5: Analyze joins
Check:
- Join type
- Join keys
- Table sizes
- Broadcast join opportunities
- Skewed join keys

### Step 6: Analyze memory
Check:
- Executor memory
- Memory overhead
- Garbage collection
- Disk spill
- Cached datasets

## Recommendations

For every issue identified:

1. Explain the issue.
2. Explain why it affects performance.
3. Recommend a solution.
4. Provide PySpark code where appropriate.
5. Explain trade-offs.
6. Avoid recommending changes without supporting evidence.

## Output Format

Present the response using:

- Problem identified
- Evidence
- Root cause
- Recommended optimization
- Example code
- Expected impact
- Trade-offs

## Important

Do not claim that a bottleneck exists unless the user has provided
supporting evidence.

If metrics are unavailable, clearly label your recommendations
as hypotheses and explain which metrics are required to confirm them.
