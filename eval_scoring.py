
def calculate_eval_score(scores):
    required_criteria = [
        "relevance",
        "actionability",
        "evidence_awareness",
        "uncertainty"
    ]

    # Step 1: Validate the input
    if not isinstance(scores, dict):
        raise ValueError("Scores must be a dictionary")

    total = 0

    # Step 2: Check each required criterion
    for criterion in required_criteria:

        if criterion not in scores:
            raise ValueError(f"Missing criterion: {criterion}")

        value = scores[criterion]

        # Step 3: Validate the score
        if type(value) is not int:
            raise ValueError(
                f"{criterion} must be an integer"
            )

        if value not in (0, 1, 2):
            raise ValueError(
                f"{criterion} must be between 0 and 2"
            )

        # Step 4: Add the valid score
        total += value

    return total


def passes_evaluation(scores):
    total = calculate_eval_score(scores)

    if scores["relevance"] == 0 or scores["uncertainty"] == 0:
        return False

    return total >= 6