## Week 3 – Day 14: AI Testing and Evaluation

### Chatbot evaluation
- Created manual labels for chatbot responses.
- Implemented rule-based and similarity-based evaluation checks.
- Compared evaluator results using four outcome categories.
- Repeated chatbot queries to investigate response consistency.

### Mock support agent testing
- Created parametrized regression tests in `tests/test_agent.py`.
- Checked tool selection, tool arguments, order statuses and the number of tool calls.
- Identified incorrect tool usage and documented expected behaviour.

### Running the tests

Run the regression tests in `tests/`:

```bash
pytest -v
```

Run the Day 14 chatbot evaluation experiments separately:

```bash
pytest experiments/ -v
```

Some mock support agent tests intentionally fail because they expose incorrect agent behaviour. These failures are retained as regression evidence and should not be hidden by weakening the expected assertions.