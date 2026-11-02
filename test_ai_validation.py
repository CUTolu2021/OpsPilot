import pytest
from ai_validation import validate_ai_analysis

def test_valid_analysis():
    ai_response = {
    'possible_cause': 'The Make.com scenario or the upstream API it calls is exceeding a rate limit, either because scenario execution frequency or concurrent operations spiked (for example, a webhook burst or a schedule running too often) or because the target service enforces a per-minute or per-day request quota that the current workload exceeds. This is a hypothesis that has not yet been verified.', 
    'recommended_action': "Identify the failing module and its target API from the Make.com scenario execution history, then check the target API's rate-limit headers (such as Retry-After or X-RateLimit-Remaining) on recent responses. Temporarily reduce the scenario schedule or concurrency, and add or increase delay and retry with exponential backoff on the HTTP module or the affected connection before re-enabling full throughput.", 
    'evidence_needed': ['Make.com scenario execution logs showing timestamps and frequency of runs around the incident window', 'HTTP 429 response headers from the target API, including Retry-After and any X-RateLimit fields', 'Count of requests per minute or hour sent by the scenario compared with the documented rate limit of the target API', 'Evidence of a recent change in scenario schedule, trigger volume, or number of concurrent operations', "Confirmation of whether the 429 errors come from Make.com's own platform limits or from the external API, based on the error source in the module output", 'Whether the error rate drops after reducing request frequency or adding retry delays']
    }
    assert validate_ai_analysis(ai_response) == ai_response

def test_missing_key():
    ai_response = {
        'possible_cause': 'The Make.com scenario or the upstream API it calls is exceeding a rate limit, either because scenario execution frequency or concurrent operations spiked (for example, a webhook burst or a schedule running too often) or because the target service enforces a per-minute or per-day request quota that the current workload exceeds. This is a hypothesis that has not yet been verified.', 
        'evidence_needed': ['Make.com scenario execution logs showing timestamps and frequency of runs around the incident window', 'HTTP 429 response headers from the target API, including Retry-After and any X-RateLimit fields', 'Count of requests per minute or hour sent by the scenario compared with the documented rate limit of the target API', 'Evidence of a recent change in scenario schedule, trigger volume, or number of concurrent operations', "Confirmation of whether the 429 errors come from Make.com's own platform limits or from the external API, based on the error source in the module output", 'Whether the error rate drops after reducing request frequency or adding retry delays']
        }
    with pytest.raises(ValueError):
        validate_ai_analysis(ai_response)

def test_invalid_data_type():
    ai_response = {
    'possible_cause': 'The Make.com scenario or the upstream API it calls is exceeding a rate limit, either because scenario execution frequency or concurrent operations spiked (for example, a webhook burst or a schedule running too often) or because the target service enforces a per-minute or per-day request quota that the current workload exceeds. This is a hypothesis that has not yet been verified.', 
    'recommended_action': "Identify the failing module and its target API from the Make.com scenario execution history, then check the target API's rate-limit headers (such as Retry-After or X-RateLimit-Remaining) on recent responses. Temporarily reduce the scenario schedule or concurrency, and add or increase delay and retry with exponential backoff on the HTTP module or the affected connection before re-enabling full throughput.", 
    'evidence_needed': 'Make.com scenario execution logs showing timestamps and frequency of runs around the incident window'
    }
    with pytest.raises(ValueError):
        validate_ai_analysis(ai_response)

def test_empty_strings():
    ai_response = {
    'possible_cause': 'The Make.com scenario or the upstream API it calls is exceeding a rate limit, either because scenario execution frequency or concurrent operations spiked (for example, a webhook burst or a schedule running too often) or because the target service enforces a per-minute or per-day request quota that the current workload exceeds. This is a hypothesis that has not yet been verified.', 
    'recommended_action': "", 
    'evidence_needed': []
    }
    with pytest.raises(ValueError):
        validate_ai_analysis(ai_response)