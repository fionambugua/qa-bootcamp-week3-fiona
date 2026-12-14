
import pytest


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: orders 1, 24 and 48 "
        "reference nonexistent customers."
    ),
)
def test_every_order_has_existing_customer(db):
    query = """
        SELECT o.id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """
    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found orders without existing customers: {violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: faraji.bello@example.com "
        "and neema.achola@example.com are duplicated."
    ),
)
def test_customer_emails_are_unique(db):
    query = """
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """
    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found duplicate customer emails: {violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: order items 77, 110, 130 and 135 "
        "have invalid quantities."
    ),
)
def test_order_item_quantities_are_positive(db):
    query = """
        SELECT id, quantity
        FROM order_items
        WHERE quantity < 1 OR quantity IS NULL;
    """
    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found order items with invalid quantities: {violations}"
    )


def test_product_stock_is_non_negative(db):
    query = """
        SELECT id, stock
        FROM products
        WHERE stock < 0;
    """
    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found products with negative stock: {violations}"
    )
