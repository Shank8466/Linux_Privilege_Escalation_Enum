# Linux Privilege Escalation Enumeration Tool

A beginner Python project for collecting Linux system information during authorized security assessments. I built it to practice Python, learn how Linux stores system information, and understand how enumeration tools organize their findings.

**Status:** Early prototype. The script prints results to the terminal; it does not exploit vulnerabilities or generate a report file.

## Current features

The script collects and displays:

- Usernames listed in `/etc/passwd`
- Operating system details from `/etc/os-release`
- Kernel version information
- System architecture, hostname, current username, and user ID
- Group names listed in `/etc/group`
- Whether `gcc`, `g++`, `clang`, and `make` are available
- Files with the SUID permission bit set
- The contents of `/etc/crontab`

## Requirements

- Linux
- Python 3
- Standard Linux command-line utilities

The script uses only Python’s standard library. No additional Python packages are required.

## Run locally

From the project directory:

```bash
python3 audit.py
```

Run the script only on machines you own or have permission to assess.

## Known limitations

- The process and sudo-permission checks currently print the literal text `res.stdout` instead of the command output.
- The SUID scan can encounter permission errors or take a long time.
- The cron check reads `/etc/crontab` only, not every location where Linux stores scheduled tasks.
- The script lists group names but does not yet identify the current user’s group memberships.
- The script collects information but does not determine whether a finding is exploitable.

