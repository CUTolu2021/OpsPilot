
def validate_ai_analysis(analysis):
    # 1. Check dictionary
    if not isinstance(analysis, dict):
        raise ValueError("Returned output is not a valid dictionary")

    # 2. Check required keys
    elif (
        "possible_cause" not in analysis
        or "recommended_action" not in analysis
        or "evidence_needed" not in analysis
    ):
        raise ValueError("AI response is missing required keys")

    # 3. Check data types
    elif (
        not isinstance(analysis["possible_cause"], str)
        or not isinstance(analysis["recommended_action"], str)
        or not isinstance(analysis["evidence_needed"], list)
        or not all(
            isinstance(item, str)
            for item in analysis["evidence_needed"]
        )
    ):
        raise ValueError("AI response contains invalid data types")

    # 4. Check for empty required text
    elif (
        not analysis["possible_cause"].strip()
        or not analysis["recommended_action"].strip()
    ):
        raise ValueError("AI response contains empty required text")

    # 5. Check evidence content
    elif (
        not analysis["evidence_needed"]
        or any(
            not item.strip()
            for item in analysis["evidence_needed"]
        )
    ):
        raise ValueError("AI response has missing or empty evidence")

    # 6. Return validated data
    else:
        return analysis
