
import json
from app import get_response

with open("evaluation.json", "r", encoding="utf-8") as file:
    tests = json.load(file)["tests"]

passed = 0
total_tokens = 0

print("GROUNDED ASSISTANT EVALUATION")
print("=" * 40)

for number, test in enumerate(tests, start=1):
    result = get_response(test["question"])

    status_correct = (
        result["status"] == test["expected_status"]
    )

    keyword_correct = (
        test["expected_keyword"].lower()
        in result["answer"].lower()
    )

    success = status_correct and keyword_correct

    if success:
        passed += 1

    total_tokens += result["total_tokens"]

    print(f"\nTest {number}: {test['question']}")
    print("Expected:", test["expected_status"])
    print("Actual:", result["status"])
    print("Result:", "PASS" if success else "FAIL")
    print("Estimated tokens:", result["total_tokens"])

score = (passed / len(tests)) * 100

print("\n" + "=" * 40)
print("EVALUATION SUMMARY")
print("Total tests:", len(tests))
print("Passed:", passed)
print("Failed:", len(tests) - passed)
print(f"Evaluation score: {score:.2f}%")
print("Total estimated tokens:", total_tokens)
print("API cost: $0.00 (no paid API used)")
print("=" * 40)
