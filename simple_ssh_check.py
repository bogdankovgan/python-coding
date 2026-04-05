# Very simple: read hostnames from a file and see if SSH (port 22) answers.
# Put one name per line in hosts.txt (lines starting with # are skipped).
#
# Run: python simple_ssh_check.py

import os
import socket

HOSTS_FILE = "hosts.txt"
WAIT_SECONDS = 5

if not os.path.isfile(HOSTS_FILE):
    print("Create", HOSTS_FILE, "with one hostname per line, then run this script again.")
    raise SystemExit(1)

with open(HOSTS_FILE, encoding="utf-8") as file:
    for line in file:
        line = line.strip()

        # Skip empty lines and comments
        if line == "" or line.startswith("#"):
            continue

        host = line

        # Try to connect to port 22 (SSH)
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(WAIT_SECONDS)
            sock.connect((host, 22))
            sock.close()
            print("OK   ", host)
        except OSError:
            print("FAIL ", host)
