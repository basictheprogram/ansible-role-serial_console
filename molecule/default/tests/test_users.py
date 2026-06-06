"""Tests that support_users are added to the dialout group."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from ._data import USERNAMES

if TYPE_CHECKING:
    from testinfra.host import Host


def test_dialout_group_exists(host: Host) -> None:
    """The dialout group exists on the host."""
    group = host.group("dialout")
    assert group.exists


@pytest.mark.parametrize("username", USERNAMES)
def test_user_in_dialout_group(host: Host, username: str) -> None:
    """Each support user is a member of the dialout group."""
    user = host.user(username)
    assert user.exists
    assert "dialout" in user.groups
