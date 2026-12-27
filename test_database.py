
import pytest

from database import (
    create_database,
    get_information,
    add_information,
    update_information,
    delete_information
)


@pytest.fixture
def test_db(tmp_path):
    """Create an isolated database for each test."""
    db_path = str(tmp_path / "test_expenses.db")
    create_database(db_path)
    return db_path


def test_create_database(test_db):
    """Verify that a new database is empty."""
    assert get_information(test_db) == []


def test_add_transaction(test_db):
    add_information(
        "2026-12-27",
        "Groceries",
        "Food",
        50.0,
        "Expense",
        test_db
    )

    transactions = get_information(test_db)

    assert len(transactions) == 1
    assert transactions[0][1:] == (
        "2026-12-27",
        "Groceries",
        "Food",
        50.0,
        "Expense"
    )


def test_update_transaction(test_db):
    add_information(
        "2026-12-27",
        "Groceries",
        "Food",
        50.0,
        "Expense",
        test_db
    )

    transaction_id = get_information(test_db)[0][0]

    update_information(
        transaction_id,
        "2026-12-28",
        "Weekly groceries",
        "Food",
        75.0,
        "Expense",
        test_db
    )

    transaction = get_information(test_db)[0]

    assert transaction[1:] == (
        "2026-12-28",
        "Weekly groceries",
        "Food",
        75.0,
        "Expense"
    )


def test_delete_transaction(test_db):
    add_information(
        "2026-12-27",
        "Bus ticket",
        "Transport",
        3.0,
        "Expense",
        test_db
    )

    transaction_id = get_information(test_db)[0][0]

    delete_information(transaction_id, test_db)

    assert get_information(test_db) == []


def test_multiple_transactions(test_db):
    add_information(
        "2026-12-27",
        "Salary",
        "Salary",
        2000.0,
        "Income",
        test_db
    )

    add_information(
        "2026-12-28",
        "Rent",
        "Housing",
        600.0,
        "Expense",
        test_db
    )

    transactions = get_information(test_db)

    assert len(transactions) == 2
    assert transactions[0][2] == "Rent"
    assert transactions[1][2] == "Salary"


def test_delete_nonexistent_transaction(test_db):
    delete_information(999, test_db)

    assert get_information(test_db) == []
