"""
Human-readable assertion helpers for use inside test cases.

All assertions produce clear failure messages so any QA engineer
can understand what went wrong without reading the code.

Usage:
    from core.assertions import assert_ok, assert_equal, assert_true

    assert_ok(response)
    assert_equal(location_id, 276)
    assert_true(location_id > 0, "Location ID must be a positive integer")
"""
from typing import Any

import httpx


# ── HTTP Status ────────────────────────────────────────────────────────────────

def assert_status(response: httpx.Response, expected: int) -> None:
    assert response.status_code == expected, (
        f"Expected HTTP {expected}, got {response.status_code}\n{response.text}"
    )

def assert_ok(response: httpx.Response) -> None:
    assert_status(response, 200)

def assert_created(response: httpx.Response) -> None:
    assert_status(response, 201)

def assert_no_content(response: httpx.Response) -> None:
    assert_status(response, 204)

def assert_bad_request(response: httpx.Response) -> None:
    assert_status(response, 400)

def assert_unauthorized(response: httpx.Response) -> None:
    assert_status(response, 401)

def assert_forbidden(response: httpx.Response) -> None:
    assert_status(response, 403)

def assert_not_found(response: httpx.Response) -> None:
    assert_status(response, 404)

def assert_unprocessable(response: httpx.Response) -> None:
    assert_status(response, 422)


# ── Value Assertions ───────────────────────────────────────────────────────────

def assert_true(condition: bool, message: str) -> None:
    """Assert a condition is True with a plain-English message."""
    assert condition, message


def assert_equal(actual: Any, expected: Any, message: str = "") -> None:
    """Assert two values are equal."""
    assert actual == expected, (
        message or f"Expected {expected!r} but got {actual!r}"
    )


def assert_not_none(value: Any, message: str) -> None:
    """Assert a value is not None."""
    assert value is not None, message


def assert_not_empty(value: Any, message: str) -> None:
    """Assert a value is not None, empty string, empty list, or zero."""
    assert value, message


# ── Response Body ──────────────────────────────────────────────────────────────

def assert_field(response: httpx.Response, key: str, expected: Any = ...) -> Any:
    """Assert key exists in JSON body; optionally assert its value. Returns the value."""
    body = response.json()
    assert key in body, f"Key '{key}' missing from response: {body}"
    value = body[key]
    if expected is not ...:
        assert value == expected, f"response['{key}']: expected {expected!r}, got {value!r}"
    return value


def assert_list_response(response: httpx.Response, *, min_length: int = 0) -> list:
    """Assert response is 200 and body is (or contains) a list."""
    assert_ok(response)
    body = response.json()
    items = body if isinstance(body, list) else body.get("data", body)
    assert isinstance(items, list), f"Expected list response, got {type(items).__name__}: {body}"
    assert len(items) >= min_length, f"Expected >= {min_length} items, got {len(items)}"
    return items
