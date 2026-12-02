#!/usr/bin/env python3
import sys, json, subprocess
from datetime import datetime

try:
    raw_input = sys.stdin.readline()
    data = json.loads(raw_input)

    srcip = None
    if "parameters" in data and "alert" in data["parameters"]:
        alert = data["parameters"]["alert"]
        if "data" in alert and "srcip" in alert["data"]:
            srcip = alert["data"]["srcip"]
        elif "srcip" in alert:
            srcip = alert["srcip"]

    if srcip:
        # 1. Drop the IP
        subprocess.run(["iptables", "-I", "INPUT", "-s", srcip, "-j", "DROP"], check=False)
        
        # 2. Log execution time in MILLISECONDS
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
        with open("/var/ossec/logs/active-responses.log", "a") as log_file:
            log_file.write(f"{now} active-response/bin/block-ssh.py {srcip} blocked\n")
            
except Exception as e:
    with open("/tmp/block-ssh-error.log", "w") as f:
        f.write(str(e))
