"""Tests for authentication manager."""

import pytest
from src.auth.auth_manager import AuthManager


@pytest.fixture
def auth():
    return AuthManager()


def test_create_session(auth):
    token = auth.create_session(1, "alice")
    assert token is not None
    assert len(token) > 10


def test_validate_valid_token(auth):
    token = auth.create_session(1, "alice")
    session = auth.validate_token(token)
    assert session is not None
    assert session["username"] == "alice"


def test_validate_invalid_token(auth):
    result = auth.validate_token("not-a-real-token")
    assert result is None


def test_revoke_token(auth):
    token = auth.create_session(1, "alice")
    auth.revoke_token(token)
    assert auth.validate_token(token) is None


def test_is_valid(auth):
    token = auth.create_session(1, "bob")
    assert auth.is_valid(token) is True
    auth.revoke_token(token)
    assert auth.is_valid(token) is False


def test_active_sessions(auth):
    t1 = auth.create_session(1, "alice")
    t2 = auth.create_session(2, "bob")
    assert auth.active_sessions() == 2


def test_revoke_all_for_user(auth):
    t1 = auth.create_session(1, "alice")
    t2 = auth.create_session(1, "alice")
    auth.revoke_all_for_user(1)
    assert auth.validate_token(t1) is None
    assert auth.validate_token(t2) is None
