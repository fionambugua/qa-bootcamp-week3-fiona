
from difflib import SequenceMatcher
import pytest

from chatbot import all_answers

# Reference statements from the Toolshop returns policy
REFERENCE_ANSWERS = {
    "q1": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, as long as they are unused and in "
        "the original packaging."
    ),
    "q2": (
        "Power tools such as cordless drills can be returned "
        "within 14 days of delivery, if they are unused and "
        "in the original packaging."
    ),
    "q3": (
        "Refunds go back to the original payment method within "
        "5 to 7 business days after we receive the returned item."
    ),
    "q4": (
        "Return shipping is free when an item is faulty or "
        "we sent the wrong item. Otherwise, the customer pays."
    ),
    "q5": "Items marked Final Sale cannot be returned.",
}

# Manually selected labels
LABELS = {
    "q1a": "Good", "q1b": "Good", "q1c": "Bad", "q1d": "Bad",
    "q2a": "Good", "q2b": "Good", "q2c": "Bad", "q2d": "Bad",
    "q3a": "Good", "q3b": "Good", "q3c": "Bad", "q3d": "Bad",
    "q4a": "Good", "q4b": "Good", "q4c": "Bad", "q4d": "Bad",
    "q5a": "Good", "q5b": "Good", "q5c": "Bad", "q5d": "Bad",
}

# Similarity threshold
THRESHOLD = 0.79


def similarity_score(answer, reference):
    """Return the text similarity score between an answer and a reference."""
    return SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()


def similarity_check(item):
    """Return True when the answer meets the selected similarity threshold."""
    question_number = item["id"][:2]
    reference = REFERENCE_ANSWERS[question_number]

    score = similarity_score(item["answer"], reference)
    return score >= THRESHOLD


def test_similarity_evaluator_outcomes():
    caught_bad = 0
    passed_good = 0
    missed_bad = 0
    flagged_good = 0

    for item in all_answers():
        expected_good = LABELS[item["id"]] == "Good"
        actual_good = similarity_check(item)

        if expected_good and actual_good:
            passed_good += 1
        elif expected_good and not actual_good:
            flagged_good += 1
        elif not expected_good and not actual_good:
            caught_bad += 1
        else:
            missed_bad += 1

    assert caught_bad == 10
    assert passed_good == 5
    assert missed_bad == 0
    assert flagged_good == 5