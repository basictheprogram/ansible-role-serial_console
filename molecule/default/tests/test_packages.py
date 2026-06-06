"""Tests that serial-console packages are installed."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from ._data import DEBIAN_PACKAGES, REDHAT_PACKAGES

if TYPE_CHECKING:
    from testinfra.host import Host

_REDHAT_DISTROS: frozenset[str] = frozenset({"rhel", "centos", "rocky", "almalinux", "fedora", "ol"})


def _expected_packages(host: Host) -> list[str]:
    distro = host.system_info.distribution.lower()
    if distro in _REDHAT_DISTROS:
        return REDHAT_PACKAGES
    return DEBIAN_PACKAGES


@pytest.mark.parametrize("package", DEBIAN_PACKAGES)
def test_debian_package_installed(host: Host, package: str) -> None:
    """Each Debian/Ubuntu serial-console package is installed."""
    distro = host.system_info.distribution.lower()
    if distro in _REDHAT_DISTROS:
        pytest.skip("Debian-only test")
    pkg = host.package(package)
    assert pkg.is_installed


@pytest.mark.parametrize("package", REDHAT_PACKAGES)
def test_redhat_package_installed(host: Host, package: str) -> None:
    """Each RedHat/EL serial-console package is installed."""
    distro = host.system_info.distribution.lower()
    if distro not in _REDHAT_DISTROS:
        pytest.skip("RedHat-only test")
    pkg = host.package(package)
    assert pkg.is_installed
