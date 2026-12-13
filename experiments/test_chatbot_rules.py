
import pytest
from chatbot import all_answers, ask

# Manual evaluation labels
LABELS = {
    "q1a": "Good",
    "q1b": "Good",
    "q1c": "Bad",
    "q1d": "Bad",
    "q2a": "Good",
    "q2b": "Good",
    "q2c": "Bad",
    "q2d": "Bad",
    "q3a": "Good",
    "q3b": "Good",
    "q3c": "Bad",
    "q3d": "Bad",
    "q4a": "Good",
    "q4b": "Good",
    "q4c": "Bad",
    "q4d": "Bad",
    "q5a": "Good",
    "q5b": "Good",
    "q5c": "Bad",
    "q5d": "Bad",
}


def rule_check(question, answer):
    """Return True when an answer follows the relevant returns policy."""
    text = answer.lower()
    question = question.lower()

    # General items: 30 days, unused and original packaging
    if "hammer" in question:
        return (
            (
                "30 days" in text
                or "one month" in text
                or "within a month" in text
            )
            and "unused" in text
            and (
                "original packaging" in text
                or "original box" in text
            )
            and "shipping costs" not in text
        )

    # Power tools: 14 days, unused and original packaging
    if "cordless drill" in question:
        return (
            ("14 days" in text or "two weeks" in text)
            and "unused" in text
            and (
                "original packaging" in text
                or "original box" in text
                or "in its box" in text
            )
            and "60 days" not in text
        )

    # Refunds: 5–7 business days after receiving the returned item
    if "refund" in question:
        return (
            (
                "5 to 7" in text
                or "5–7" in text
                or "between 5 and 7" in text
            )
            and (
                "business days" in text
                or "working days" in text
            )
            and "instant" not in text
            and "request the return" not in text
        )

    # Faulty items: free return shipping
    if "shipping" in question or "broken" in question:
        return (
            (
                "free" in text
                or "cover" in text
                or "we do" in text
            )
            and "replacement" not in text
        )

    # Final Sale items cannot be returned
    if "final sale" in question:
        return (
            (
                "cannot be returned" in text
                or "not eligible for return" in text
            )
            and "store credit" not in text
        )

    return False


@pytest.mark.parametrize(
    "item",
    all_answers(),
    ids=lambda item: item["id"]
)
def test_rule_check_matches_manual_label(item):
    expected_good = LABELS[item["id"]] == "Good"
    actual_good = rule_check(item["question"], item["answer"])

    assert actual_good == expected_good, (
        f"{item['id']}: expected {LABELS[item['id']]}, "
        f"but rule evaluator returned "
        f"{'Good' if actual_good else 'Bad'}"
    )
def test_chatbot_answers_question_one_ten_times():
    question = "Can I return a hammer I bought 3 weeks ago?"

    answers = [ask(question) for _ in range(10)]

    passing_answers = sum(
        rule_check(question, answer)
        for answer in answers
    )

    assert passing_answers >= 8, (
        f"Expected at least 8 passing answers out of 10, "
        f"but got {passing_answers}"
    )