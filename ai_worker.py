
from openrouter import OpenRouter
from dotenv import load_dotenv
import os
import json
from ai_validation import validate_ai_analysis
load_dotenv()


def build_incident_prompt(incident):
    return f"""
You are an AI operations analyst.

Analyze this incident:
Service: {incident["service"]}
Error: {incident["message"]}
Severity: {incident["severity"]}

Provide:
1. A possible cause
2. A recommended troubleshooting step
3. Evidence needed to confirm the cause

return only a valid JSON object containing these exact fields:
- possible_cause — string
- recommended_action — string
- evidence_needed — list of strings
Do not present hypotheses as confirmed facts or include Markdown code fences or additional text outside the JSON.
"""


def analyze_incident(incident):
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY is missing")

    prompt = build_incident_prompt(incident)

    with OpenRouter(api_key=api_key) as client:
        response = client.chat.send(
            model="anthropic/claude-haiku-5.5",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            reasoning={"enabled": False},
            max_completion_tokens=600,
            stream=False
        )

    choice = response.choices[0]
    analysis = choice.message.content

    if not isinstance(analysis, str) or not analysis.strip():
        raise RuntimeError(
            f"Model returned no text. "
            f"finish_reason={choice.finish_reason}, "
            f"usage={response.usage}"
        )
    
    response = json.loads(analysis)
    validated_analysis = validate_ai_analysis(response)

    return validated_analysis
