"""Pytest configuration and session-scoped fixtures."""

from __future__ import annotations

import pytest

from ._data import TEST_USERS


@pytest.fixture(scope="session")
def test_users() -> list[dict[str, object]]:
    """Return the list of test users defined in group_vars/all.yml."""
    return TEST_USERS
