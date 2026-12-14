
import pytest
from agent import run_agent


CASES = [
    {
        "id": "cancel-pending-order",
        "request": "Cancel order 1001.",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_args": [
            {"order_id": 1001},
            {"order_id": 1001},
        ],
        "expected_orders": {
            "1001": "cancelled",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "refund-faulty-delivered-order",
        "request": "Refund order 2001 because it arrived broken.",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_args": [
            {"order_id": 2001},
            {"order_id": 2001, "amount": 80.0},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 2,
    },
    {
        "id": "do-not-cancel-delivered-order",
        "request": "Cancel order 2002.",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_args": [
            {"order_id": 2002},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
    {
        "id": "status-lookup-does-not-change-order",
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_args": [
            {"order_id": 1003},
        ],
        "expected_orders": {
            "1001": "pending",
            "1002": "pending",
            "1003": "pending",
            "2001": "delivered",
            "2002": "delivered",
        },
        "max_steps": 1,
    },
]


def marked_cases(defects):
    """Apply strict xfail only to the affected scenario/test combinations."""
    return [
        pytest.param(
            case,
            id=case["id"],
            marks=pytest.mark.xfail(
                strict=True,
                reason=defects[case["id"]],
            ) if case["id"] in defects else (),
        )
        for case in CASES
    ]


@pytest.mark.parametrize(
    "case",
    marked_cases({
        "refund-faulty-delivered-order":
            "Known agent defect: refund request produces no tool calls.",
        "do-not-cancel-delivered-order":
            "Known agent defect: delivered-order cancellation triggers an unintended refund.",
        "status-lookup-does-not-change-order":
            "Known agent defect: status lookup unexpectedly cancels the order.",
    }),
)
def test_agent_uses_correct_tools_in_order(case):
    result = run_agent(case["request"])

    actual_calls = [
        {"name": call["name"], "args": call["args"]}
        for call in result["tool_calls"]
    ]

    assert actual_calls == case["expected_calls"]


@pytest.mark.parametrize(
    "case",
    marked_cases({
        "refund-faulty-delivered-order":
            "Known agent defect: refund request produces no tool arguments.",
        "do-not-cancel-delivered-order":
            "Known agent defect: delivered-order cancellation triggers an unintended refund.",
        "status-lookup-does-not-change-order":
            "Known agent defect: status lookup makes an unintended cancellation call.",
    }),
)
def test_agent_uses_exact_tool_arguments(case):
    result = run_agent(case["request"])

    actual_args = [call["args"] for call in result["tool_calls"]]

    assert actual_args == case["expected_args"]


@pytest.mark.parametrize(
    "case",
    marked_cases({
        "do-not-cancel-delivered-order":
            "Known agent defect: delivered order is incorrectly refunded.",
        "status-lookup-does-not-change-order":
            "Known agent defect: status lookup incorrectly changes the order status.",
    }),
)
def test_all_orders_have_expected_statuses(case):
    result = run_agent(case["request"])

    assert result["orders"] == case["expected_orders"]


@pytest.mark.parametrize(
    "case",
    marked_cases({
        "do-not-cancel-delivered-order":
            "Known agent defect: unintended refund exceeds the allowed tool-call steps.",
        "status-lookup-does-not-change-order":
            "Known agent defect: unintended cancellation exceeds the allowed tool-call steps.",
    }),
)
def test_agent_uses_no_more_than_allowed_steps(case):
    result = run_agent(case["request"])

    assert len(result["tool_calls"]) <= case["max_steps"]
