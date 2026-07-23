Read the Apache access log from /app/access.log.

Generate a JSON report at /app/report.json.

Success criteria:

1. The report must contain a field named `total_requests` whose value is the total number of requests in the log.
2. The report must contain a field named `unique_ips` whose value is the number of unique client IP addresses in the log.
3. The report must contain a field named `top_path` whose value is the most frequently requested request path. If multiple paths have the same highest count, choose the lexicographically smallest path.

The output must be valid JSON and written only to /app/report.json.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
