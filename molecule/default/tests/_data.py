"""Shared test constants for realtime.serial_console molecule tests."""

from __future__ import annotations

_TEST_USERS: list[dict[str, object]] = [
    {"username": "testuser1"},
    {"username": "testuser2"},
]

_USERNAMES: list[str] = [u["username"] for u in _TEST_USERS]  # type: ignore[arg-type]

_FIRMWARE_DIRS: list[str] = [
    "/var/www/html/juniper",
    "/var/www/html/fortigate",
    "/var/www/html/ontap",
    "/var/www/html/vmware",
]

_DEBIAN_PACKAGES: list[str] = [
    "screen",
    "lighttpd",
    "tftp-hpa",
    "tftpd-hpa",
    "lynx",
]

_REDHAT_PACKAGES: list[str] = [
    "screen",
    "lighttpd",
    "tftp",
    "tftp-server",
    "lynx",
]

TEST_USERS = _TEST_USERS
USERNAMES = _USERNAMES
FIRMWARE_DIRS = _FIRMWARE_DIRS
DEBIAN_PACKAGES = _DEBIAN_PACKAGES
REDHAT_PACKAGES = _REDHAT_PACKAGES
