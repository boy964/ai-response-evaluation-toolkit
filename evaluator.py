"""
AI Response Evaluation Toolkit
Rule-based response evaluation and quality scoring.
"""

import re


def tokenize(text):
    return set(re.findall(r"\b\w+\b", text.lower()))


# Reference answer similarity
def reference_similarity(response, reference):
    actual = tokenize(response)
    expected = tokenize(reference)

    if not expected:
        return 0.0

    return round(
        len(actual & expected) / len(expected) * 100, 2
    )


# Required keyword coverage
def keyword_score(response, keywords):
    if not keywords:
        return 100.0

    words = tokenize(response)

    matched = sum(
        tokenize(keyword).issubset(words)
        for keyword in keywords
    )

    return round(matched / len(keywords) * 100, 2)


# Word limit compliance
def instruction_score(response, max_words):
    if max_words <= 0:
        raise ValueError("Word limit must be positive")

    count = len(response.split())

    return 100.0 if 0 < count <= max_words else 0.0


# Overall response evaluation
def evaluate_response(
    response, reference, keywords, max_words=100
):
    similarity = reference_similarity(response, reference)
    coverage = keyword_score(response, keywords)
    compliance = instruction_score(response, max_words)

    overall = (
        similarity * 0.5
        + coverage * 0.3
        + compliance * 0.2
    )

    return {
        "reference_similarity": similarity,
        "keyword_coverage": coverage,
        "instruction_compliance": compliance,
        "overall_score": round(overall, 2)
    }


# Compare two AI responses
def compare_responses(
    response_a, response_b, reference, keywords
):
    a = evaluate_response(
        response_a, reference, keywords
    )

    b = evaluate_response(
        response_b, reference, keywords
    )

    if a["overall_score"] > b["overall_score"]:
        winner = "Response A"
    elif b["overall_score"] > a["overall_score"]:
        winner = "Response B"
    else:
        winner = "Tie"

    return {
        "response_a": a,
        "response_b": b,
        "preferred_response": winner
    }


if __name__ == "__main__":
    reference = "Concrete contains cement water and aggregates"

    response = "Concrete contains cement water and aggregates"

    keywords = ["cement", "water", "aggregates"]

    result = evaluate_response(
        response, reference, keywords
    )

    print("AI RESPONSE EVALUATION")
    print("-" * 35)

    for metric, score in result.items():
        print(f"{metric}: {score}%")
