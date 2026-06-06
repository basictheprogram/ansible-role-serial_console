realtime.serial_console
=======================

[![Ansible Galaxy](https://img.shields.io/badge/galaxy-realtime.serial__console-blue?logo=ansible)](https://galaxy.ansible.com/ui/standalone/roles/realtime/serial_console/)
[![Ansible Galaxy Downloads](https://img.shields.io/ansible/role/d/realtime/serial_console)](https://galaxy.ansible.com/ui/standalone/roles/realtime/serial_console/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platforms](https://img.shields.io/badge/platforms-Ubuntu%20%7C%20Debian%20%7C%20EL-informational)](https://galaxy.ansible.com/ui/standalone/roles/realtime/serial_console/)

Configures a serial-console support station used by network engineers for
out-of-band device access and firmware distribution.

The role:

- Installs `screen`, `lighttpd`, `tftpd-hpa`, and `lynx`
- Creates web-served directories under `/var/www/html/` for Juniper, Fortigate, ONTAP, and VMware firmware
- Enables lighttpd directory listing
- Optionally rsyncs Juniper, ONTAP, and VMware firmware from host-local paths
- Rsyncs Fortigate firmware from the role's `files/` directory
- Enables SSH password authentication (Debian/Ubuntu >= major version 16)
- Adds support users to the `dialout` group for serial port access

Requirements
------------

- Ansible core >= 2.20
- `ansible.posix` collection (for `ansible.posix.synchronize`)
- The host must have `rsync` installed (required by `ansible.posix.synchronize`)
- For Fortigate firmware: pre-stage files under `files/Fortigate/<model>/` in the role

Supported Platforms
-------------------

| OS      | Versions                        |
|---------|---------------------------------|
| Ubuntu  | jammy (22.04), noble (24.04), resolute (26.04) |
| Debian  | bookworm (12), trixie (13)      |
| EL      | 9                               |

Role Variables
--------------

### `defaults/main.yml` — user-overridable

| Variable           | Default                                      | Description |
|--------------------|----------------------------------------------|-------------|
| `directories`      | `[juniper, fortigate, ontap, vmware]`        | Subdirectory names created under `/var/www/html/` |
| `juniper_version`  | `"12.3R12.4"`                                | Juniper firmware version string |
| `juniper_package`  | computed from `juniper_version`              | Full Juniper firmware filename |
| `fortigate_versions` | `["5.0.9", "5.2.9", "5.4.3"]`             | Fortigate firmware version list (reference) |
| `fortigate_models` | `[FGT60D, FW80CM, FWF20C, FWF50E, FWF60C, FWF30D]` | Fortigate model list — each gets a web directory |
| `ontap_versions`   | `["814P1_q_image.tgz", "805_q_image.tgz"]`  | ONTAP firmware filenames (reference) |
| `vmware_versions`  | see `defaults/main.yml`                      | VMware release/file list (reference) |

### Set in `host_vars` — per-host paths

| Variable        | Required | Description |
|-----------------|----------|-------------|
| `juniper_path`  | no       | Controller-local path to Juniper firmware; rsynced when defined |
| `ontap_path`    | no       | Controller-local path to ONTAP firmware; rsynced when defined |
| `vmware_path`   | no       | Controller-local path to VMware firmware; rsynced when defined |
| `support_users` | no       | List of user dicts (`username` required); each user added to `dialout` |

### `vars/` — OS-specific (loaded via `include_vars`, not user-overridable)

| File              | Variable                 | Packages installed |
|-------------------|--------------------------|--------------------|
| `vars/Debian.yml` | `serial_console_packages` | screen, lighttpd, tftp-hpa, tftpd-hpa, lynx |
| `vars/Ubuntu.yml` | `serial_console_packages` | screen, lighttpd, tftp-hpa, tftpd-hpa, lynx |
| `vars/RedHat.yml` | `serial_console_packages` | screen, lighttpd, tftp, tftp-server, lynx |

Task Flow
---------

1. **include_vars** — load OS-specific package list from `vars/`
2. **Preflight** — assert Ansible >= 2.20, `directories` is non-empty, each `support_users` entry has a `username`
3. **Package install** — `apt` (Debian/Ubuntu) or `dnf` (RedHat)
4. **SSH** — enable `PasswordAuthentication yes` in `/etc/ssh/sshd_config` on Ubuntu/Debian >= 16
5. **Directories** — create `/var/www/html/<name>/` with mode `02775`, group `admin`
6. **Firmware sync** — rsync Juniper, ONTAP, VMware from host paths (skipped if path undefined); rsync Fortigate from role `files/`
7. **HTTP cleanup** — remove default lighttpd index file; enable `dir-listing` module
8. **Users** — add each `support_users` entry to the `dialout` group

Dependencies
------------

None.

Example Playbook
----------------

```yaml
- hosts: console_servers
  roles:
    - role: realtime.serial_console
      vars:
        support_users:
          - username: engineer1
          - username: engineer2
```

With firmware sync:

```yaml
- hosts: console_servers
  roles:
    - role: realtime.serial_console
```

```yaml
# host_vars/console01.yml
juniper_path: /mnt/firmware/juniper/
ontap_path: /mnt/firmware/ontap/
vmware_path: /mnt/firmware/vmware/
```

License
-------

MIT

Author Information
------------------

Bob Tanner
