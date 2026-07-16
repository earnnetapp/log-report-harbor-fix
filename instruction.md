Analyze the Apache-style access log at `/app/access.log` and create `/app/report.json`.

`/app/report.json` must satisfy all of these success criteria:

1. It is valid JSON with exactly three top-level keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is an integer equal to the number of non-empty lines in `/app/access.log`.
3. `unique_ips` is an integer equal to the number of distinct client IP addresses, where the client IP is the first whitespace-delimited field of each non-empty line.
4. `top_path` is a string containing the request path that appears most often in the quoted HTTP request field. Count paths across all HTTP methods. If multiple paths are tied, choose the lexicographically smallest path.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
