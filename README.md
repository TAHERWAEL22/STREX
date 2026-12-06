# STREX

STREX is a command-line tool that runs autonomous AI agents to penetration-test an application. You give it a target (a URL, domain, IP, repository or API spec). The agents probe it inside a Docker sandbox and report the vulnerabilities they confirm.

Python 3.12+, Docker and an LLM API key are needed for scanning. The command is `strex`.

## Built on Strix

STREX is a derivative of [UseStrix/strix](https://github.com/UseStrix/strix), which is released under the Apache License 2.0. The scanning engine, agents and tools come from that project.

What was changed in this repository:

- Rebranded from Strix to STREX (package name, command name, interface text).
- Removed the telemetry code, so STREX does not send usage data.
- Removed the managed-cloud client.
- Project docs and metadata updated for this fork.

The control panel for STREX, a bilingual dashboard with scan history and live output, is a separate project: [STREX-VaultGuard-Suite](https://github.com/TAHERWAEL22/STREX-VaultGuard-Suite).

## License and attribution

This repository is licensed under the Apache License 2.0. The full text is in [LICENSE](LICENSE) and is unchanged. The original project name, its copyright notices and its license are kept, and modifications are listed above as the license requires. The upstream project does not ship a separate NOTICE file; if it adds one, it should be carried over here.

All credit for the original work goes to the Strix authors. This fork is not endorsed by or affiliated with them.

## Use responsibly

Only scan targets you own or have written permission to test.
