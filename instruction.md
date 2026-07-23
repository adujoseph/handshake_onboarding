There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON
summary report to `/app/report.json`.

Your `/app/report.json` must satisfy all of the following:

1. The file exists and contains valid JSON (a single object).
2. It has a `total_requests` field: an integer equal to the number of non-empty
   lines in `/app/access.log`.
3. It has a `unique_ips` field: an integer equal to the number of distinct client
   IP addresses (the first field of each log line).
4. It has a `top_path` field: a string equal to the most frequently requested
   path across all HTTP methods (GET, POST, PUT, DELETE, HEAD, PATCH). If there
   is a tie, any of the tied paths is accepted.
