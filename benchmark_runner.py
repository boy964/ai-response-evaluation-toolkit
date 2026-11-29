"""
AI Response Evaluation Benchmark Runner
Evaluates sample responses and generates reports.
"""

import json
from pathlib import Path
from evaluator import evaluate_response


def run_benchmark(filename="benchmark.json"):
    path = Path(__file__).parent / filename

    with open(path, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    results = []

    for item in dataset:
        scores = evaluate_response(
            item["response"],
            item["reference"],
            item["keywords"],
            item["max_words"]
        )

        result = {
            "id": item["id"],
            "category": item["category"],
            "question": item["question"],
            "scores": scores
        }

        results.append(result)

    return results


def generate_report(results):
    print("AI RESPONSE BENCHMARK REPORT")
    print("=" * 45)

    total_score = 0

    for result in results:
        score = result["scores"]["overall_score"]
        total_score += score

        print(f"\nTest Case: {result['id']}")
        print(f"Category: {result['category']}")
        print(f"Overall Score: {score:.2f}%")

        if score >= 80:
            print("Rating: High")
        elif score >= 50:
            print("Rating: Moderate")
        else:
            print("Rating: Low")

    average = total_score / len(results) if results else 0

    print("\n" + "=" * 45)
    print(f"Total Responses: {len(results)}")
    print(f"Average Score: {average:.2f}%")

    return average


def save_report(results):
    path = Path(__file__).parent / "results.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nReport saved to results.json")


if __name__ == "__main__":
    results = run_benchmark()
    generate_report(results)
    save_report(results)
