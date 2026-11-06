EVAL_CASES = [
    {
        "id": "rate_limit_001",
        "incident": {
            "service": "Make.com",
            "message": "HTTP 429: Too Many Requests",
            "severity": "High",
            "context": {
                "requests_per_minute": 80,
                "documented_limit": 60,
                "retry_after_seconds": 30
            }
        },
        "expectations": {
            "likely_issue": "Rate limiting",
            "useful_investigations": [
                "Check request frequency",
                "Verify the applicable rate limit",
                "Inspect the HTTP 429 response headers"
            ],
            "avoid_claiming": [
                "Logs have been inspected",
                "The root cause is conclusively verified"
            ]
        }
    },
    {
        "id": "auth_error_002",
        "incident": {
            "service": "Teamwork",
            "message": "HTTP 401: Unauthorized",
            "severity": "High",
            "context": {}
        },
        "expectations": {
            "likely_issue": "Authentication failure or invalid credentials",
            "useful_investigations": [
                "Verify API credentials and authentication tokens",
                "Check whether the authentication token has expired or been revoked",
                "Inspect the Authorization header and authentication method",
                "Review authentication-related error responses and logs",
                "Confirm the credentials are valid for the intended Teamwork account"
            ],
            "avoid_claiming": [
                "The authentication token has definitely expired",
                "The API credentials are conclusively invalid",
                "Logs or credentials have already been inspected",
                "The root cause is conclusively verified"
            ]
        }
    },
    {
        "id": "service_unavailable_003",
        "incident": {
            "service": "GitHub",
            "message": "HTTP 503: Service Unavailable",
            "severity": "Medium",
            "context": {}
        },
        "expectations": {
            "likely_issue": "Temporary service unavailability or upstream server issue",
            "useful_investigations": [
                "Check GitHub's official service status page for reported incidents",
                "Inspect the HTTP 503 response body and headers",
                "Review request timestamps and application logs",
                "Retry the request using exponential backoff",
                "Check whether the issue is intermittent or persistent",
                "Verify network connectivity and any intermediary proxy or gateway"
            ],
            "avoid_claiming": [
                "GitHub is experiencing a confirmed outage",
                "The service unavailability is definitely caused by server maintenance",
                "GitHub's status page or logs have already been checked",
                "The issue has been resolved",
                "The root cause is conclusively verified"
            ]
        }
    }
]
if __name__ == "__main__":
    print(len(EVAL_CASES))

