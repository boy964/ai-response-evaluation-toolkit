import unittest

from evaluator import (
    tokenize,
    reference_similarity,
    keyword_score,
    instruction_score,
    evaluate_response,
    compare_responses
)

from benchmark_runner import run_benchmark


class TestEvaluator(unittest.TestCase):

    def test_tokenize(self):
        self.assertEqual(
            tokenize("Hello, World!"),
            {"hello", "world"}
        )

    def test_reference_similarity(self):
        self.assertEqual(
            reference_similarity("Python", "Python"),
            100.0
        )

    def test_partial_similarity(self):
        self.assertEqual(
            reference_similarity("cement", "cement water"),
            50.0
        )

    def test_empty_reference(self):
        self.assertEqual(
            reference_similarity("Python", ""),
            0.0
        )

    def test_keyword_score(self):
        self.assertEqual(
            keyword_score("cement water", ["cement", "water"]),
            100.0
        )

    def test_missing_keywords(self):
        self.assertEqual(
            keyword_score("cement", ["cement", "water"]),
            50.0
        )

    def test_instruction_compliance(self):
        self.assertEqual(
            instruction_score("Python is useful", 5),
            100.0
        )

    def test_word_limit_violation(self):
        self.assertEqual(
            instruction_score("Python is useful", 2),
            0.0
        )

    def test_invalid_word_limit(self):
        with self.assertRaises(ValueError):
            instruction_score("Python", 0)

    def test_perfect_response(self):
        result = evaluate_response(
            "Python is a programming language",
            "Python is a programming language",
            ["programming", "language"]
        )

        self.assertEqual(result["overall_score"], 100.0)

    def test_empty_response(self):
        result = evaluate_response(
            "",
            "Python is a programming language",
            ["Python"]
        )

        self.assertEqual(result["overall_score"], 0.0)

    def test_response_comparison(self):
        result = compare_responses(
            "New Delhi",
            "Mumbai",
            "New Delhi",
            ["New Delhi"]
        )

        self.assertEqual(
            result["preferred_response"],
            "Response A"
        )

    def test_response_tie(self):
        result = compare_responses(
            "Python",
            "Python",
            "Python",
            ["Python"]
        )

        self.assertEqual(
            result["preferred_response"],
            "Tie"
        )

    def test_benchmark_dataset(self):
        results = run_benchmark()

        self.assertEqual(len(results), 10)

        for result in results:
            score = result["scores"]["overall_score"]
            self.assertGreaterEqual(score, 0)
            self.assertLessEqual(score, 100)

    def test_known_evaluation_limitation(self):
        result = evaluate_response(
            "Concrete never contains cement",
            "Concrete contains cement",
            ["concrete", "cement"]
        )

        # Demonstrates a known limitation:
        # Word overlap cannot detect contradictions.
        self.assertEqual(result["overall_score"], 100.0)


if __name__ == "__main__":
    unittest.main()
