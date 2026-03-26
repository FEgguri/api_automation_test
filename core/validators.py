from __future__ import annotations


def assert_user_structure(user: dict) -> None:
    assert isinstance(user["id"], int)
    assert isinstance(user["name"], str)
    assert isinstance(user["username"], str)
    assert isinstance(user["email"], str)
    assert isinstance(user["address"], dict)
    assert isinstance(user["company"], dict)

