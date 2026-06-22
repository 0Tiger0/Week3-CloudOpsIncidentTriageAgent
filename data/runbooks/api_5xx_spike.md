# API 5xx Error Runbook

## Symptoms
- Increased 500, 502, or 504 errors
- Customer-facing failures

## Investigation Steps
1. Check deployment history
2. Review service dependencies
3. Inspect application logs
4. Validate upstream services

## Recommended Actions
- Roll back deployment if error spike started immediately after release
- Restart unhealthy services
- Verify dependency availability