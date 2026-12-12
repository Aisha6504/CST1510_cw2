import sqlite3
from unittest.mock import patch
import pandas as pd
import pytest
import requests

from app_model.db import create_tables
from app_model.users import register_user, login_user, password_meets_requirements
from app_model.records import (
    create_record,
    get_data_as_dataframe,
    update_record_cases,
    delete_record_by_country,
)
from fetch_data import tidy_data, get_data


@pytest.fixture
def mem_conn():
    conn = sqlite3.connect(":memory:")
    create_tables(conn)
    conn.execute("""
        CREATE TABLE records (
            country TEXT,
            continent TEXT,
            cases INTEGER,
            deaths INTEGER,
            population INTEGER
        )
    """)
    conn.commit()
    yield conn
    conn.close()


def test_password_meets_requirements_edge_cases():
    assert password_meets_requirements("short!1") is False
    assert password_meets_requirements("NoSpecialChar123") is False
    assert password_meets_requirements("StrongPass!1") is True


def test_register_and_login_success(mem_conn):
    ok, _ = register_user(mem_conn, "alice", "SecretPass!1")
    assert ok is True

    row = mem_conn.execute(
        "SELECT password_hash FROM users WHERE username = ?", ("alice",)
    ).fetchone()
    assert row is not None
    assert row[0] != "SecretPass!1"

    login_ok, _ = login_user(mem_conn, "alice", "SecretPass!1")
    assert login_ok is True


def test_login_fails_with_wrong_password_mocked(mem_conn):
    register_user(mem_conn, "bob", "SecretPass!1")
    with patch("app_model.users.is_valid_hash", return_value=False) as mocked_check:
        login_ok, _ = login_user(mem_conn, "bob", "SecretPass!1")
        assert login_ok is False
        mocked_check.assert_called_once()


def test_crud_create_read_update_delete(mem_conn):
    create_record(mem_conn, "Testland", "Europe", 100, 5, 50000)
    df = get_data_as_dataframe(mem_conn)
    assert len(df) == 1
    assert df.loc[0, "cases"] == 100

    updated = update_record_cases(mem_conn, "Testland", 250, 10)
    assert updated == 1

    deleted = delete_record_by_country(mem_conn, "Testland")
    assert deleted == 1
    assert len(get_data_as_dataframe(mem_conn)) == 0


def test_duplicate_and_empty_username_rejected(mem_conn):
    ok1, _ = register_user(mem_conn, "charlie", "SecretPass!1")
    ok2, _ = register_user(mem_conn, "charlie", "SecretPass!1")
    ok3, _ = register_user(mem_conn, "   ", "SecretPass!1")

    assert ok1 is True
    assert ok2 is False
    assert ok3 is False


def test_tidy_data_drops_missing_required_columns():
    raw_df = pd.DataFrame([
        {
            "country": "Validland",
            "continent": "Asia",
            "cases": 1000,
            "deaths": 10,
            "population": 100000,
            "extra": "drop_me",
        },
        {
            "country": "MissingCont",
            "continent": None,
            "cases": 500,
            "deaths": 1,
            "population": 20000,
            "extra": "drop_me",
        },
        {
            "country": "MissingCases",
            "continent": "Europe",
            "cases": None,
            "deaths": 2,
            "population": 30000,
            "extra": "drop_me",
        },
    ])
    cleaned = tidy_data(raw_df)

    assert list(cleaned.columns) == ["country", "continent", "cases", "deaths", "population"]
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["country"] == "Validland"


def test_get_data_returns_none_on_request_error():
    with patch("fetch_data.requests.get", side_effect=requests.RequestException("Network down")):
        result = get_data("https://example.com/api", {})
        assert result is None


def test_update_and_delete_nonexistent_country_returns_zero(mem_conn):
    assert update_record_cases(mem_conn, "Ghostland", 10, 1) == 0
    assert delete_record_by_country(mem_conn, "Ghostland") == 0