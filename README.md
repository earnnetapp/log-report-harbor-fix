# Dynamo Log Report Task

This Harbor task asks an agent to parse a fixed Apache-style access log and write a JSON summary containing the total request count, number of unique client IPs, and most frequently requested path.

The environment uses a digest-pinned Python image with pinned pytest dependencies and exposes only the input log. The reference solution lives under `solution/` and is not copied into the agent image. The verifier checks the exact output schema, value types, and all three computed values, then writes `reward.txt` and a CTRF report under `/logs/verifier/`.
