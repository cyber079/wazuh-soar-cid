# Automated Post-Intrusion Detection & Response (SOAR) Prototype
**Course:** ITS64904 Computer Intrusion Detection  
**Institution:** Taylor's University  

## Overview
This repository contains the active-response scripts, Wazuh SIEM configurations, 20-trial benchmarking datasets, and validation screenshots for our Security Orchestration, Automation, and Response (SOAR) prototype. The architecture autonomously detects SSH brute-force attacks in real time using Wazuh SIEM (**Rule 5712**), dispatches filtered JSON alerts to a Discord `#alert` webhook, and executes a custom Python active-response script (`block-ssh.py`) to drop the attacker's IP via `iptables` in under one second.

## Repository Structure
```text
├── scripts/
│   ├── block-ssh.py           # Endpoint active-response script (iptables DROP + ms logging)
│   └── custom-discord.py      # Manager webhook integration script for Discord API
├── configs/
│   └── ossec-snippets.xml     # Wazuh Manager active-response & integration XML blocks
├── benchmarks/
│   └── mttr_20_trials.xlsx    # Raw timestamps and MTTD/MTTR calculations across 20 Hydra runs
└── screenshots/
    ├── 01_wazuh_rule_5712.png
    ├── 02_discord_webhook_alert.png
    ├── 03_active_responses_ms_log.png
    ├── 04_iptables_drop_verification.png
    └── 05_kali_hydra_blocked.png

## Lab Environment Topology
* **Wazuh Manager (SIEM & Orchestrator):** Central log analysis, Rule 5712 correlation, and orchestration.
* **Ubuntu Target VM (`10.0.2.4`):** Monitored SSH endpoint running Wazuh Agent and `block-ssh.py`.
* **Kali Linux VM (`10.0.2.6`):** Adversarial node executing controlled Hydra SSH brute-force trials.

## Deployment & Execution Workflow
1. **Detection:** Hydra initiates rapid SSH login attempts against `10.0.2.4`, generating failed authentication entries in `/var/log/auth.log`.
2. **Correlation:** Wazuh Manager parses the logs and triggers **Rule 5712** (*Level 10: sshd: brute force trying to get access to the system*).
3. **Notification:** The `<integration>` block filtered to `<rule_id>5712</rule_id>` triggers `custom-discord.py` to post a JSON alert to Discord `#alert`.
4. **Mitigation:** Wazuh Manager triggers `block-ssh.py` on the Ubuntu Agent, executing `iptables -I INPUT -s <srcip> -j DROP` and recording millisecond timestamps in `/var/ossec/logs/active-responses.log`.
