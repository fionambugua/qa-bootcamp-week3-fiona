import pytest
@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: orders 1, 24 and 48 reference nonexistent customers."
)
def test_every_order_has_existing_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c
        ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    print("Orders without existing customers:", len(violations))

    assert len(violations) == 0

@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: faraji.bello@example.com and neema.achola@example.com are duplicated."
)
def test_no_duplicate_customer_emails(db):
    query = """
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """

    cursor = db.execute(query)
    violations = cursor.fetchall()

    print("Duplicate customer emails:", len(violations))

    assert len(violations) == 0
