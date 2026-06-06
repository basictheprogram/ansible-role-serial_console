# TODO — realtime.serial_console sync session 2026-06-06

## What was done

### Step 1 — Config files synced from _template
- `.ansible-lint` — overwritten (adds loop_var_prefix, full enable_list, args[module] suppression)
- `.gitignore` — overwritten (replaced large generic file with minimal Ansible-specific one)
- `.pre-commit-config.yaml` — overwritten (ruff v0.15.16, upstream ansible-lint hook, autoupdate)
- `.yamllint` — overwritten (adds explanatory comments)
- `ruff.toml` — copied (was missing)

### Step 1b — Legacy CI files
No Travis, Jenkins, or CircleCI files found.

### Step 2 — CLAUDE.md generated
New file. Covers role description, commit scopes, consumer-side variable docs,
and the implementation order for outstanding work.

### Step 3 — ansible-core 2.20 compliance
- `tasks/main.yml`: replaced `ansible_facts["lsb"]["major_release"]` with
  `ansible_facts['distribution_major_version']`
- `tasks/main.yml`: converted two `with_items:` loops to `loop:`
- `tasks/main.yml`: `recursive: yes` → `recursive: true`
- `handlers/main.yml`: `enabled: yes` / `daemon_reload: yes` → `true`
- RedHat OS family retained (EL 9 is in platforms)

### Step 4 — Lint / argument_specs.yml
- `meta/argument_specs.yml` completely rewritten — removed fictional
  `network_interface`/`ip_address` boilerplate and replaced with all actual
  role variables (`directories`, `juniper_*`, `fortigate_*`, `ontap_*`,
  `vmware_*`, `support_users`). Added `__limitations__` section.

### Step 5 — meta/main.yml refactored
- `min_ansible_version` bumped to `"2.20"`
- `description` rewritten to accurately describe the role
- `issue_tracker_url` added (GitLab)
- Platforms trimmed: dropped xenial, bionic, focal (EOL), bullseye (near EOL)
- Platforms added: resolute (Ubuntu 26.04)
- `galaxy_tags` expanded from 2 to 16 tags

### Step 6 — defaults/ vs vars/ cleanup
- Created `vars/RedHat.yml` with `serial_console_packages` (screen, lighttpd, tftp, tftp-server, lynx)
- Fixed `tasks/redhat.yml`: renamed `support_users_packages` → `serial_console_packages`
  and updated task name to match

### Step 7 — Preflight assertions
- Created `tasks/preflight.yml`: asserts ansible >= 2.20, `directories` is non-empty,
  each `support_users` entry has a `username`
- Wired into `tasks/main.yml` after include_vars, before first host-touching task

### Step 8 — README rewritten
- Replaced boilerplate entirely
- Covers: requirements, supported platforms table, role variables table (defaults +
  host_vars + OS vars), task flow, example playbook

### Steps 9–13 — Molecule scaffold created
- `molecule/default/molecule.yml`: platforms for jammy, noble, bookworm, trixie, el9;
  testinfra verifier; resolute commented out pending geerlingguy image
- `molecule/default/converge.yml`: apt/dnf cache update pre_tasks; EPEL pre_task for EL;
  admin group creation
- `molecule/default/group_vars/all.yml`: anonymous test fixtures (testuser1, testuser2)
- `molecule/default/tests/__init__.py`, `_data.py`, `conftest.py`
- `molecule/default/tests/test_packages.py`: OS-aware package install checks
- `molecule/default/tests/test_users.py`: dialout group membership checks
- `molecule/default/tests/test_serial_console.py`: firmware dirs, lighttpd service,
  default index removal
- `molecule/requirements.txt`: pinned minimum versions

---

## Open items / TODOs

### High priority

- **Write DESIGN.md** covering:
  - Firmware sync strategy (why Fortigate uses role files/ while Juniper/ONTAP/VMware
    use host paths — or whether this should be unified)
  - `support_users` data model and where it should be defined (group_vars vs host_vars)
  - Policy on force-enabling SSH password auth (which host classes, why)

- **lighttpd dir-listing on EL**: the `lighttpd-enable-mod` command is Debian-specific.
  The task will fail on RedHat hosts. A separate `tasks/redhat.yml` block is needed
  to enable dir-listing via `/etc/lighttpd/conf.d/` or equivalent.

- **`files/Fortigate/` is empty**: the Fortigate rsync task references
  `files/Fortigate/<model>/` but that directory doesn't exist in the role.
  Either populate it or make the task conditional like the other firmware syncs.

- **`zzz.diff`**: scratch file sitting at repo root. Delete it.

### Medium priority

- **resolute (Ubuntu 26.04) molecule image**: geerlingguy image not yet published.
  Uncomment platform in `molecule/default/molecule.yml` once available.

- **EL 10 support**: not added to platforms per user decision. Revisit when hosts
  are upgraded.

- **SSH password auth `when:` condition**: the `distribution_major_version` check
  (`>= 16`) means the task runs on Debian too (Debian 16 doesn't exist yet, but
  Debian 12 has major version 12 which is < 16, so the task is silently skipped on
  Debian). Confirm this is intentional — if Debian hosts also need SSH password auth
  enabled, the condition needs updating.

- **`ansible.cfg`**: the role root has an `ansible.cfg` that isn't standard for a role.
  It should either be removed or documented.

### Low priority

- **`fortigate_versions` var**: defined in defaults but not used in any active task
  (the with_nested loop is commented out). Remove or restore.

- **`ontap_versions` / `vmware_versions`**: defined in defaults but not referenced in
  tasks — they appear to be reference-only. Document this clearly in argument_specs.yml
  or remove them.

- **Molecule test for SSH password auth**: `test_serial_console.py` doesn't check
  `/etc/ssh/sshd_config`. Add a test once the Debian `when:` condition question is resolved.
