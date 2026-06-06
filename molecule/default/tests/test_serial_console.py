"""Tests for serial-console host configuration."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from ._data import FIRMWARE_DIRS

if TYPE_CHECKING:
    from testinfra.host import Host


@pytest.mark.parametrize("path", FIRMWARE_DIRS)
def test_firmware_directory_exists(host: Host, path: str) -> None:
    """Each firmware web directory exists under /var/www/html/."""
    d = host.file(path)
    assert d.exists
    assert d.is_directory


@pytest.mark.parametrize("path", FIRMWARE_DIRS)
def test_firmware_directory_mode(host: Host, path: str) -> None:
    """Firmware directories have setgid mode 02775."""
    d = host.file(path)
    assert d.exists
    # mode includes setgid (02000) + rwxrwsr-x (0775)
    assert oct(d.mode) == "0o2775" or d.mode == 0o2775


@pytest.mark.parametrize("path", FIRMWARE_DIRS)
def test_firmware_directory_owner(host: Host, path: str) -> None:
    """Firmware directories are owned by root."""
    d = host.file(path)
    assert d.exists
    assert d.user == "root"


def test_lighttpd_service_running(host: Host) -> None:
    """Lighttpd is running and enabled."""
    svc = host.service("lighttpd")
    assert svc.is_running
    assert svc.is_enabled


def test_default_index_absent(host: Host) -> None:
    """The default lighttpd index file has been removed."""
    f = host.file("/var/www/html/index.lighttpd.html")
    assert not f.exists
